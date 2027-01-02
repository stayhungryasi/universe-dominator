#!/usr/bin/env python3
"""
데일리 스크립트의 Claude 모델 한 곳 (2026-12 월간 모델 점검).

왜: 가벼운 일(번역·요약·분류·칼럼)의 기본 모델 이름이 스크립트 10곳에 글자로 박혀 있었다. 새 세대가 나올 때마다
10곳을 고쳐야 했고, 키가 못 쓰는 모델로 바꾸면 그 일들이 한꺼번에 조용히 선다.

하는 일:
  · HAIKU      — 가벼운 일의 기본 모델(지금 Haiku 5.5: 입력 $0.10 · 출력 $0.50 / MTok, Haiku 4.5 의 1/10)
  · HAIKU_PREV — 물러날 모델(Haiku 4.5)
  · post()     — requests.post 와 같은 모양. 본문의 모델이 PREV 표에 있으면
      ① max_tokens 에 여유를 얹는다: 새 토크나이저는 같은 글을 약 30% 더 많은 토큰으로 세고, 사고(adaptive
         thinking)가 기본으로 켜져 사고 토큰이 max_tokens 몫을 먹는다(상한 = 사고 + 응답)
      ② API 가 모델·옵션을 거절하면(HTTP 400·403·404) **그 호출만** 옛 모델·옛 상한으로 한 번 다시 보내고
         로그에 남긴다. 일시 오류(429·5xx·시간 초과)는 가리지 않는다 — 모델을 바꿔도 낫지 않고 호출자가 이미 다룬다
  표에 없는 모델(Sonnet 등)은 손대지 않고 그대로 보낸다.

비용 계량(api_meter)은 requests 의 요청 한 곳을 보므로 이 경유 호출도 그대로 잡힌다(물러난 호출은 옛 모델 단가로).
"""
import sys

HAIKU = "claude-haiku-5-5"
HAIKU_PREV = "claude-haiku-4-5"
PREV = {HAIKU: HAIKU_PREV}          # 새 모델 → 물러날 모델
TOKEN_RATIO = 1.3                   # 새 토크나이저(4.7 이후 공통): 같은 글 ≈ 30% 더 많은 토큰
THINK_HEADROOM = 4000               # 사고 몫 여유(출력 토큰)
REJECTED = (400, 403, 404)          # 모델 없음 · 권한 없음 · 옵션 거절


def roomy(max_tokens):
    """새 모델용 상한 — 응답 몫(30% 더) + 사고 몫."""
    return int(int(max_tokens) * TOKEN_RATIO) + THINK_HEADROOM


def post(url, headers=None, json=None, timeout=None):
    """requests.post 와 같은 응답을 돌려준다(상태 코드 판정·raise_for_status 는 호출자 몫 그대로)."""
    import requests
    body = dict(json or {})
    model = body.get("model")
    prev = PREV.get(model)
    if not prev:
        return requests.post(url, headers=headers, json=body, timeout=timeout)
    first = dict(body)
    if isinstance(first.get("max_tokens"), int):
        first["max_tokens"] = roomy(first["max_tokens"])
    r = requests.post(url, headers=headers, json=first, timeout=timeout)
    if getattr(r, "status_code", 200) not in REJECTED:
        return r
    print(f"[모델] {model} 거절(HTTP {r.status_code}) — 이 호출만 {prev} 로 물러납니다", file=sys.stderr)
    back = dict(body)
    back["model"] = prev
    back.pop("output_config", None)
    return requests.post(url, headers=headers, json=back, timeout=timeout)
