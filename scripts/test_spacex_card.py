#!/usr/bin/env python3
"""
SpaceX 데일리 카드뉴스 회귀 테스트 (2026-12-07) — scripts/spacex_card.py
① 새 소식만(이미 실은 회차·공시·보도 묶음 제외, 이틀 넘은 옛 소식 제외) ② 새 글을 짓지 않는다(원문 문장의 부분만)
③ 권고 목적 문장은 뺀다 ④ 보낸 뒤에만 날짜를 찍는다(앨범 실패 → 글 판, 둘 다 실패 → 찍지 않음) ⑤ 공개 채널 폴백 없음
⑥ 일일 점검이 '카드뉴스 마지막 발송'을 말한다 ⑦ 배선(데일리 full 커밋 뒤 실행 요청 · 카드 워크플로)
실행: python scripts/test_spacex_card.py   (네트워크·브라우저 없이 돈다 — 실제 렌더는 spacex-card.yml 이 한다)
"""
import json
import re
import sys
import tempfile
import unittest
from datetime import datetime, timedelta
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).parent))

import spacex_card as sc     # noqa: E402
import spacex_watch as sw    # noqa: E402

ROOT = Path(__file__).parent.parent
KST = sc.KST
NOW = datetime(2026, 12, 7, 8, 50, tzinfo=KST)

ST = {"run": {"run_id": "2026-12-06-event-r2", "run_date": "2026-12-06", "mode": "event", "run_number": 36,
              "summary": ["FCC 우주국이 결정문으로 위성 100만 기를 일부 허가했다. 배치 기한은 2040 이다.",
                          "판단층: 진척은 그대로다. 비중 확대 권고.",
                          "확률 30/50/20 · 확률가중 $36."]},
      "run_history": [
          {"run_id": "2026-12-04-event", "run_date": "2026-12-04", "probs": {"bull": .25, "base": .5, "bear": .25},
           "summary": '["옛 회차 요약."]'},
          {"run_id": "2026-12-06-event", "run_date": "2026-12-06", "probs": {"bull": .25, "base": .5, "bear": .25},
           "summary": '["국방부 보도의 원천은 홍보 보도자료다."]', "pw_value": 34},
          {"run_id": "2026-12-06-event-r2", "run_date": "2026-12-06", "probs": {"bull": .3, "base": .5, "bear": .2},
           "pw_value": 36, "band": [36, 121], "mid": 68}]}


def titles(rid):
    return {"2026-12-06-event-r2": (36, "FCC 궤도 데이터센터 면허 원문 확인"),
            "2026-12-06-event": (35, "국방부 보도 원천 확인")}.get(rid, (None, ""))


COCKPIT = {"run": {"id": "2026-12-06-event-r2", "engine": "정상", "engineOk": True, "verify": [22, 22],
                   "audit": {"ok": 16, "n": 16}, "next": "2027-01-01"},
           "triggers": [{"id": "T2", "name": "12/8 락업 해제 후 30일 거래량·주가", "expected": "2026-12-08 ~ 2027-01-07",
                         "when": "D-1", "dday": 1},
                        {"id": "T6", "name": "Tesla 합병 특별위원회 결론", "expected": "2027-1H(추정)", "when": "D-25", "dday": 25},
                        {"id": "T9", "name": "지난 확인점", "expected": "2026-12-01", "when": "D+6", "dday": -6}]}
WATCH = {"events": [
    {"date": "2026-12-06", "form": "8-K", "items": "2.03", "title": "수시공시 — 직접 금융채무 발생", "accn": "A-1",
     "grade": "major", "kind": "financing", "source": "SEC EDGAR"},
    {"date": "2026-12-06", "form": "4", "title": "내부자 거래 보고", "accn": "A-2", "grade": "record", "kind": "insider"},
    {"date": "2026-12-01", "form": "8-K", "title": "옛 공시", "accn": "A-0", "grade": "major", "kind": "filing"}],
    "launches": {"starship_next": {"name": "Starship | Flight 16", "date": "2026-12-31", "status": "To Be Determined",
                                   "precision": "Month"}, "competitor_next": []}}
HOURLY = {"events": [
    {"date": "2026-12-07", "form": "8-K", "items": "1.01", "title": "수시공시 — 중요 계약 체결", "accn": "H-1",
     "grade": "urgent", "kind": "filing", "source": "SEC EDGAR"},
    {"date": "2026-12-06", "form": "8-K", "items": "2.03", "title": "수시공시 — 직접 금융채무 발생", "accn": "A-1",
     "grade": "major", "kind": "financing", "source": "SEC EDGAR"}]}
NEWS = {"decisions": [
    {"date": "2026-12-06", "action": "wake", "cluster": "pentagon-1b", "severity": "major", "category": "정부 계약",
     "claim": "국방부가 머스크의 네트워크에 접속하기 위해 약 10억 달러를 쓸 수 있다는 보도다.",
     "publishers": ["pluang", "the manila times"], "triggers": []},
    {"date": "2026-12-06", "action": "report", "cluster": "pentagon-starshield", "severity": "major", "category": "정부 계약",
     "claim": "국방부가 머스크의 네트워크에 연결하는 데에만 약 10억 달러를 쓸 수 있다.", "publishers": ["pluang"], "triggers": []},
    {"date": "2026-12-07", "action": "report", "cluster": "gpu-lease", "severity": "major", "category": "자금·신용",
     "claim": "SpaceX가 최대 513억 달러 규모 GPU 리스 계약을 체결했다.", "publishers": ["yahoo finance"], "triggers": ["T1"]},
    {"date": "2026-12-06", "action": "report", "cluster": "gpu-lease", "severity": "major", "category": "자금·신용",
     "claim": "SpaceX가 최대 513억 달러 규모 GPU 리스 계약을 체결했다.", "publishers": ["yahoo finance"], "triggers": ["T1"]},
    {"date": "2026-12-07", "action": "ignore", "cluster": "noise", "claim": "무관한 헤드라인."},
    {"date": "2026-12-03", "action": "report", "cluster": "old", "claim": "사흘 전 보도.", "publishers": ["x"]}]}
LATEST = {"meta": {"fetched_date": "2026-12-07"}, "regions": {"earth": {"stocks": [{"name": "SpaceX", "mc": 1792.0}]}},
          "watch100": [{"rank": 7, "name": "SpaceX"}]}


def snapdir(mc=1700.0, day="2026-12-06"):
    d = Path(tempfile.mkdtemp())
    (d / f"{day}.json").write_text(json.dumps({"regions": {"us": {"stocks": [{"name": "SpaceX", "mc": mc}]}}}), encoding="utf-8")
    return d


def make(state=None, **kw):
    args = dict(st=ST, cockpit=COCKPIT, watch=WATCH, hourly=HOURLY, news=NEWS, latest=LATEST, titles=titles,
                snap_dir=snapdir())
    args.update(kw)
    return sc.collect(NOW, state or {}, **args)


def visible(doc):
    return re.sub(r"<[^>]+>", " ", re.sub(r"<style>.*?</style>", " ", doc, flags=re.S))


class CollectTest(unittest.TestCase):
    def test_engine_new_runs_newest_first_within_window(self):
        dg = make()
        self.assertEqual([r["id"] for r in dg["engine"]], ["2026-12-06-event-r2", "2026-12-06-event"])   # 12/04 는 창 밖
        r = dg["engine"][0]
        self.assertEqual((r["number"], r["title"], r["mode"]), (36, "FCC 궤도 데이터센터 면허 원문 확인", "event"))
        self.assertEqual(r["prev"], {"bull": .25, "base": .5, "bear": .25})                           # 바로 앞 회차와 비교
        self.assertEqual(dg["engine"][1]["lines"], ["국방부 보도의 원천은 홍보 보도자료다."])          # JSON 문자열 요약

    def test_already_carded_items_are_not_repeated(self):
        dg = make({"sent": {"engine": ["2026-12-06-event-r2"], "events": ["H-1"], "news": ["gpu-lease"]}})
        self.assertEqual([r["id"] for r in dg["engine"]], ["2026-12-06-event"])
        self.assertNotIn("H-1", [e["key"] for e in dg["events_all"]])
        self.assertNotIn("gpu-lease", [n["key"] for n in dg["news"]])

    def test_advice_sentence_dropped_and_no_new_text(self):
        r = make()["engine"][0]
        joined = " ".join(r["lines"])
        self.assertNotIn("비중 확대", joined)
        self.assertIn("판단층: 진척은 그대로다.", joined)
        self.assertEqual(r["dropped"], 1)
        src = " ".join(ST["run"]["summary"])
        for ln in r["lines"]:                                            # 고르고 자르기만 — 원문에 없는 글자는 없다
            for sent in re.split(r"(?<=[.!?])\s+", ln):
                self.assertIn(sent.rstrip("…"), src)

    def test_events_ranked_urgent_first_and_deduped(self):
        dg = make()
        self.assertEqual([e["key"] for e in dg["events"]], ["H-1", "A-1"])         # 기록 등급·창 밖 제외 · 중복 1건
        self.assertEqual((dg["counts"]["events"], dg["counts"]["urgent"], dg["counts"]["major"]), (3, 1, 1))

    def test_news_clusters_merge_and_wake_first(self):
        dg = make()
        self.assertEqual([n["key"] for n in dg["news"]], ["pentagon-1b", "gpu-lease"])
        self.assertIn("pentagon-starshield", dg["news"][0]["covers"])               # 같은 보도의 다른 표현은 하나로
        self.assertEqual(dg["news"][1]["n"], 2)
        sent = sc.mark_sent({}, dg, NOW, "cards", 5)["sent"]
        self.assertIn("pentagon-starshield", sent["news"])                          # 묶인 키도 '실음'으로

    def test_upcoming_and_highlights(self):
        dg = make()
        self.assertEqual([t["id"] for t in dg["next"]["triggers"]], ["T2", "T6"])   # 지난 확인점 제외 · 가까운 순
        self.assertEqual(dg["next"]["launches"][0]["when"], "2026-12(월 단위)")
        tags = [h[0] for h in dg["highlights"]]
        self.assertEqual(tags[:2], ["엔진 36회차", "엔진 35회차"])
        self.assertFalse(any("접속하기" in h[1] for h in dg["highlights"]))           # 엔진을 깨운 보도는 엔진 카드에 이미

    def test_quiet_day(self):
        dg = make(st={"run": {}}, watch={"events": []}, hourly={"events": []}, news={"decisions": []})
        self.assertEqual(dg["n_new"], 0)
        self.assertIn("조용한 하루", visible(sc.card_cover(dg, 1, 2)))
        self.assertEqual([n for n, _ in sc.build_cards(dg)], ["1_cover", "2_next"])

    def test_market_change_names_its_base(self):
        dg = make()
        self.assertAlmostEqual(dg["market"]["pct"], (1792 / 1700 - 1) * 100)
        self.assertIn("전일 대비 +5.4%", visible(sc.card_cover(dg, 1, 6)))
        dg = make(snap_dir=snapdir(1792.0, "2026-12-04"))
        self.assertIn("12/4 대비 +0.0%", visible(sc.card_cover(dg, 1, 6)))

    def test_clip_keeps_whole_sentences(self):
        self.assertEqual(sc.clip("첫 문장이다. 둘째 문장은 길다.", 10), "첫 문장이다.")
        self.assertTrue(sc.clip("가" * 50 + " · " + "나" * 50, 80).endswith("…"))


class CardHtmlTest(unittest.TestCase):
    def test_every_card_credits_and_discloses(self):
        cards = sc.build_cards(make())
        self.assertEqual([n.split("_")[1] for n, _ in cards], ["cover", "engine", "engine", "events", "news", "next"])
        for name, doc in cards:
            t = visible(doc)
            self.assertIn("stayhungryasi.com", t, name)
            self.assertIn("투자 권유 아님", t, name)
            self.assertNotIn("@stayhungryasi", doc)
            self.assertNotIn("t.me/", doc)
            for field in ("run_id", "pw_value", "dday", "statusL", "run_history", "engineOk", "covers", "accn", "events_all"):
                self.assertNotIn(field, t, f"{name}: 기계 필드명 {field}")
        self.assertIn(sc.DISCLAIMER, visible(cards[1][1]))

    def test_text_is_escaped(self):
        news = {"decisions": [dict(NEWS["decisions"][2], claim="<script>x</script> 금리 <5% & 보도다.", cluster="xss")]}
        doc = dict(sc.build_cards(make(news=news)))
        html_news = next(v for k, v in doc.items() if k.endswith("_news"))
        self.assertNotIn("<script>", html_news)                            # 태그는 걸러지고(준법 문장 분리)
        self.assertIn("금리 &lt;5% &amp; 보도다.", html_news)                 # 남은 특수 문자는 이스케이프


class DueTest(unittest.TestCase):
    def test_due_rules(self):
        self.assertFalse(sc.is_due({}, NOW.replace(hour=7))[0])
        self.assertFalse(sc.is_due({"sent_date": "2026-12-07"}, NOW)[0])
        self.assertTrue(sc.is_due({"sent_date": "2026-12-06"}, NOW)[0])
        self.assertTrue(sc.is_due({"sent_date": "2026-12-07"}, NOW, force=True)[0])


class SendTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.saved = sc.STATE_PATH
        sc.STATE_PATH = self.tmp / "spacex_card.json"
        sc.DM_LOG.clear()
        self.env = mock.patch.dict("os.environ", {"TELEGRAM_BOT_TOKEN": "t", "TELEGRAM_ALERT_CHAT_ID": "owner",
                                                  "SPACEX_CARD_CHAT_ID": "", "TELEGRAM_CHAT_ID": "PUBLIC"})
        self.env.start()

    def tearDown(self):
        self.env.stop()
        sc.STATE_PATH = self.saved
        sc.DM_LOG.clear()

    def _run(self, album=(True, ""), text=(True, ""), render_fail=False, **kw):
        calls = {"album": [], "text": []}

        def renderer(cards, out):
            if render_fail:
                raise RuntimeError("no browser")
            return [self.tmp / f"{n}.png" for n, _ in cards], []

        def al(token, chat, paths, cap):
            calls["album"].append((chat, len(paths), cap))
            return album

        def tx(token, chat, body):
            calls["text"].append((chat, body))
            return text
        rc = sc.run_send(now=NOW, out_dir=self.tmp, renderer=renderer, album=al, texter=tx,
                         collector=lambda now, state: make(state), **kw)
        return rc, calls, sc.read_json(sc.STATE_PATH, {})

    def test_album_success_marks_day_and_items(self):
        rc, calls, st = self._run()
        self.assertEqual(rc, 0)
        self.assertEqual(calls["album"][0][0], "owner")                    # 소장 DM — 공개 채널(TELEGRAM_CHAT_ID) 아님
        self.assertEqual(calls["text"], [])
        self.assertEqual((st["sent_date"], st["mode"], st["cards"]), ("2026-12-07", "cards", 6))
        self.assertIn("H-1", st["sent"]["events"])
        self.assertIn("2026-12-06-event-r2", st["sent"]["engine"])
        self.assertTrue(st["dm_log"][-1]["ok"])

    def test_album_failure_falls_back_to_text(self):
        rc, calls, st = self._run(album=(False, "HTTP 400 bad"))
        self.assertEqual((rc, st["mode"], st["sent_date"]), (0, "text", "2026-12-07"))
        self.assertIn("HTTP 400 bad", calls["text"][0][1])

    def test_render_failure_sends_text_without_album(self):
        rc, calls, st = self._run(render_fail=True)
        self.assertEqual(calls["album"], [])
        self.assertIn("카드 렌더 실패", calls["text"][0][1])
        self.assertEqual(st["mode"], "text")

    def test_total_failure_does_not_mark_the_day(self):
        rc, calls, st = self._run(album=(False, "HTTP 500"), text=(False, "HTTP 500"))
        self.assertEqual(rc, 1)
        self.assertNotIn("sent_date", st)
        self.assertEqual([x["ok"] for x in st["dm_log"]], [False, False])

    def test_unregistered_never_falls_back_to_public(self):
        with mock.patch.dict("os.environ", {"TELEGRAM_ALERT_CHAT_ID": ""}):
            rc, calls, st = self._run()
        self.assertEqual((rc, calls["album"], calls["text"]), (1, [], []))
        self.assertNotIn("sent_date", st)
        self.assertEqual(st["dm_log"][-1]["why"], "unregistered")

    def test_card_chat_variable_wins(self):
        with mock.patch.dict("os.environ", {"SPACEX_CARD_CHAT_ID": "private-channel"}):
            _, calls, _ = self._run()
        self.assertEqual(calls["album"][0][0], "private-channel")

    def test_already_sent_today_is_silent(self):
        sc.STATE_PATH.write_text(json.dumps({"sent_date": "2026-12-07"}), encoding="utf-8")
        rc, calls, _ = self._run()
        self.assertEqual((rc, calls["album"], calls["text"]), (0, [], []))

    def test_dry_run_changes_nothing(self):
        rc, calls, st = self._run(dry=True)
        self.assertEqual((rc, calls["album"], st), (0, [], {}))


class HeartbeatTest(unittest.TestCase):
    def test_card_line(self):
        self.assertIn("아직 발송 기록 없음", sw.card_line({}, NOW))
        ok = sw.card_line({"sent_at": "2026-12-06T08:52+09:00", "mode": "cards", "cards": 5}, NOW)
        self.assertIn("12/6 08:52 (카드 5장)", ok)
        self.assertNotIn("⚠️", ok)
        old = sw.card_line({"sent_at": "2026-12-05T08:52+09:00", "mode": "text"}, NOW)
        self.assertIn("⚠️", old)
        self.assertIn("글 판", old)

    def test_heartbeat_reads_card_state(self):
        d = Path(tempfile.mkdtemp())
        (d / "spacex_card.json").write_text(json.dumps({"sent_at": "2026-12-06T08:52+09:00", "mode": "cards",
                                                        "cards": 5}), encoding="utf-8")
        with mock.patch.object(sw, "DATA_DIR", d):
            msg = sw.heartbeat_message({}, {}, {}, NOW)
        self.assertIn("데일리 카드뉴스 마지막 발송: 12/6 08:52", msg)


class WiringTest(unittest.TestCase):
    def _block(self, y, needle):
        i = y.index(needle)
        j = y.find("- name:", i)
        return y[y.rindex("- name:", 0, i):(j if j > 0 else len(y))]

    def test_daily_dispatches_after_commit_on_full_runs(self):
        y = (ROOT / ".github" / "workflows" / "daily-update.yml").read_text(encoding="utf-8")
        b = self._block(y, "python scripts/spacex_card.py --dispatch")
        self.assertIn("env.FULL_RUN == 'true'", b)
        self.assertIn("continue-on-error: true", b)
        self.assertNotIn("TELEGRAM", b)
        self.assertLess(y.index("name: Commit if changed"), y.index("spacex_card.py --dispatch"))

    def test_card_workflow(self):
        y = (ROOT / ".github" / "workflows" / "spacex-card.yml").read_text(encoding="utf-8")
        self.assertNotIn("TELEGRAM_CHAT_ID:", y)                              # 공개 채널은 넘기지 않는다
        self.assertLess(y.index("spacex_card.py --due"), y.index("playwright install"))   # 무거운 설치는 차례일 때만
        self.assertIn("steps.due.outputs.due == 'true'", self._block(y, "playwright install"))
        self.assertIn("playwright==1.63.0", y)
        self.assertIn("fonts-noto-cjk fonts-ibm-plex", y)
        self.assertIn("git add data/spacex_card.json", y)
        self.assertNotIn("TELEGRAM_BOT_TOKEN", self._block(y, "spacex_card.py --due"))

    def test_single_clock_entry(self):
        src = (ROOT / "scripts" / "spacex_card.py").read_text(encoding="utf-8")
        self.assertEqual(src.count("datetime.now("), 1)                      # 시계 입구 하나(㉑)


if __name__ == "__main__":
    unittest.main(verbosity=2)
