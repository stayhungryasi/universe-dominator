#!/usr/bin/env python3
"""
모델 한 곳(claude_models) 테스트 (2026-12 월간 모델 점검)
① 새 모델은 상한에 여유(토크나이저 30% + 사고 몫)를 얹어 보낸다 ② 거절(400·403·404)이면 그 호출만 옛 모델·옛 상한으로
③ 일시 오류(429·5xx)는 물러나지 않는다 ④ 표에 없는 모델은 손대지 않는다 ⑤ 호출자의 본문 사전을 바꾸지 않는다
⑥ 배선 — 데일리 스크립트에 옛 모델 이름이 글자로 남아 있지 않고, 가벼운 호출은 전부 이 모듈을 거친다
⑦ 새 모델·옛 모델 모두 단가표에 있다(미등록이면 비용이 빈칸이 된다)
실행: python scripts/test_claude_models.py
"""
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))

import api_meter as am        # noqa: E402
import claude_models as cm    # noqa: E402

S = Path(__file__).parent
URL = "https://api.anthropic.com/v1/messages"
LIGHT = ("buffett_scout", "fetch_calendar", "fetch_pioneers", "fetch_research", "fetch_signals",
         "fetch_translations", "signal_column", "weekly_column", "translate_content", "companion_essays")


class Resp:
    def __init__(self, status):
        self.status_code = status


def run(statuses, body):
    sent = []

    def fake(url, headers=None, json=None, timeout=None):
        sent.append(dict(json))
        return Resp(statuses[len(sent) - 1])
    with mock.patch("requests.post", fake):
        r = cm.post(URL, headers={}, json=body, timeout=5)
    return r, sent


class PostTest(unittest.TestCase):
    def test_headroom_on_new_model(self):
        body = {"model": cm.HAIKU, "max_tokens": 200, "messages": []}
        r, sent = run([200], body)
        self.assertEqual(r.status_code, 200)
        self.assertEqual(len(sent), 1)
        self.assertEqual(sent[0]["model"], "claude-haiku-5-5")
        self.assertEqual(sent[0]["max_tokens"], 260 + cm.THINK_HEADROOM)
        self.assertEqual(body["max_tokens"], 200)                    # 호출자 사전은 그대로

    def test_rejected_falls_back_once(self):
        for code in (400, 403, 404):
            body = {"model": cm.HAIKU, "max_tokens": 8000, "messages": [], "output_config": {"effort": "low"}}
            r, sent = run([code, 200], body)
            self.assertEqual(r.status_code, 200)
            self.assertEqual(len(sent), 2)
            self.assertEqual(sent[1]["model"], "claude-haiku-4-5")
            self.assertEqual(sent[1]["max_tokens"], 8000)            # 옛 모델은 옛 상한(64K 출력 모델)
            self.assertNotIn("output_config", sent[1])

    def test_fallback_failure_is_returned(self):
        r, sent = run([404, 404], {"model": cm.HAIKU, "max_tokens": 100})
        self.assertEqual(r.status_code, 404)
        self.assertEqual(len(sent), 2)                               # 한 번만 물러난다

    def test_transient_not_masked(self):
        for code in (429, 500, 529):
            r, sent = run([code], {"model": cm.HAIKU, "max_tokens": 100})
            self.assertEqual(r.status_code, code)
            self.assertEqual(len(sent), 1)

    def test_other_models_untouched(self):
        body = {"model": "claude-sonnet-5-5", "max_tokens": 16000, "output_config": {"effort": "low"}}
        r, sent = run([400], body)
        self.assertEqual(r.status_code, 400)
        self.assertEqual(sent, [body])


class SonnetTest(unittest.TestCase):
    """2027-01: 사실 모델·뉴스 판정 Sonnet 5.5 → 5.6 (같은 단가 · 같은 토크나이저 · 사고 늘 켜짐)."""

    def test_headroom_is_thinking_only(self):
        body = {"model": cm.SONNET, "max_tokens": 16000, "output_config": {"effort": "medium"}}
        r, sent = run([200], body)
        self.assertEqual(sent[0]["model"], "claude-sonnet-5-6")
        self.assertEqual(sent[0]["max_tokens"], 16000 + cm.THINK_HEADROOM)   # 토크나이저 배수 없음
        self.assertEqual(sent[0]["output_config"], {"effort": "medium"})     # 노력은 호출자가 준 그대로

    def test_rejected_falls_back_to_55_with_same_effort(self):
        for code in (400, 403, 404):
            body = {"model": cm.SONNET, "max_tokens": 6000, "output_config": {"effort": "low"}}
            r, sent = run([code, 200], body)
            self.assertEqual(r.status_code, 200)
            self.assertEqual(len(sent), 2)
            self.assertEqual(sent[1]["model"], "claude-sonnet-5-5")
            self.assertEqual(sent[1]["max_tokens"], 6000)                    # 옛 모델은 옛 상한
            self.assertEqual(sent[1]["output_config"], {"effort": "low"})    # 옛 모델이 돌던 설정 그대로

    def test_caller_can_keep_400(self):
        body = {"model": cm.SONNET, "max_tokens": 6000, "tools": []}
        sent = []

        def fake(url, headers=None, json=None, timeout=None):
            sent.append(dict(json))
            return Resp([400, 200][len(sent) - 1])
        with mock.patch("requests.post", fake):
            r = cm.post(URL, headers={}, json=body, timeout=5, rejected=(403, 404))
        self.assertEqual(r.status_code, 400)                                 # 400 은 호출자에게 그대로
        self.assertEqual(len(sent), 1)

    def test_wiring(self):
        for name in ("companion_essays", "translate_content", "spacex_news"):
            src = (S / (name + ".py")).read_text(encoding="utf-8")
            self.assertIn("claude_models.SONNET", src, name)
            self.assertNotIn('"claude-sonnet-5-5"', src, name)
        # 사실 모델·판정 호출이 requests.post 로 직접 나가면 물러남 경로가 없다
        news = (S / "spacex_news.py").read_text(encoding="utf-8")
        self.assertNotIn('requests.post("https://api.anthropic.com', news)
        essays = (S / "companion_essays.py").read_text(encoding="utf-8")
        self.assertNotIn('requests.post("https://api.anthropic.com', essays)

    def test_priced_same_as_55(self):
        self.assertEqual(am.price_of(cm.SONNET), am.price_of(cm.SONNET_PREV))
        self.assertEqual(am.price_of("claude-opus-5-6"), am.price_of("claude-opus-5-5"))


class WiringTest(unittest.TestCase):
    def test_no_hardcoded_old_model(self):
        left = [p.name for p in sorted(S.glob("*.py"))
                if not p.name.startswith("test_") and p.name not in ("claude_models.py", "api_meter.py")
                and "claude-haiku-4-5" in p.read_text(encoding="utf-8")]
        self.assertEqual(left, [])

    def test_light_scripts_go_through_module(self):
        for name in LIGHT:
            src = (S / (name + ".py")).read_text(encoding="utf-8")
            self.assertIn("claude_models.HAIKU", src, name)
            self.assertIn("claude_models.post(", src, name)

    def test_models_are_priced(self):
        self.assertEqual(am.price_of(cm.HAIKU)[:2], (0.10, 0.50))
        self.assertEqual(am.price_of(cm.HAIKU_PREV)[:2], (1.0, 5.0))
        self.assertEqual(am.price_of("claude-fable-5-2")[:2], (8.0, 40.0))


if __name__ == "__main__":
    unittest.main()
