"""
fetch_calendar.py — 시장 주요일정 자동 수집

3층 구조:
  ① 고정 일정 (data/calendar_fixed.json) — FOMC 등 공표된 확정 일정. 수동 관리(연 1회).
  ② 실적발표 — Finnhub 무료 API (FINNHUB_API_KEY 없으면 건너뜀)
       대상: 우주지배자(전 지역) + 잠재지배자 중 미국 상장 티커
  ③ 뉴스 이벤트 — 이미 수집된 research.json 기사에서 Claude(Haiku)가
       미래 일정(실적 예정·상장·분할 등)만 추출 (ANTHROPIC_API_KEY 없으면 건너뜀)

출력: data/calendar.json  (오늘 이후 60일 내 일정, 날짜순)
모든 층은 실패해도 서로 독립 — 파이프라인 안 깨짐.
"""
import os
import sys
import json
import re
import time
from pathlib import Path
from datetime import datetime, timedelta, timezone, date
import api_meter  # noqa: F401 — API 비용 계량(관찰만 · ㉗)
import claude_models

import requests
import html as html_mod
import urllib.parse
import xml.etree.ElementTree as ET

KST = timezone(timedelta(hours=9))
TODAY = datetime.now(KST)
TODAY_D = TODAY.date()

HERE = Path(__file__).parent.parent
DATA_DIR = HERE / "data"
LATEST_PATH = DATA_DIR / "latest.json"
RESEARCH_PATH = DATA_DIR / "research.json"
FIXED_PATH = DATA_DIR / "calendar_fixed.json"
OUT_PATH = DATA_DIR / "calendar.json"

HORIZON_DAYS = 60   # 오늘부터 N일 내 일정만
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0 Safari/537.36"


# ───────────────────────── 대상 종목 ─────────────────────────
def load_watch():
    """우주(전 지역)+잠재 종목 → {us_ticker: name}. 미국형 티커(점 없음)만."""
    watch = {}
    try:
        d = json.loads(LATEST_PATH.read_text(encoding="utf-8"))
        pools = []
        for region in d.get("regions", {}).values():
            stocks = region.get("stocks", region) if isinstance(region, dict) else region
            pools.extend(stocks or [])
        pools.extend(d.get("latent", []))
        # ★ 2026-08 PLTR 사고 수리: 글로벌 시총 100위 전체를 감시망에 편입.
        #    (기존엔 지역별 TOP 20 + 잠재뿐 → 글로벌 21~100위 중 어느 지역
        #     TOP 20에도 못 드는 종목이 사각지대였다)
        w100 = d.get("watch100", [])
        pools.extend(w100)
        for s in pools:
            tk = (s.get("ticker") or "").strip().upper()
            if tk and "." not in tk and tk not in watch:
                watch[tk] = s.get("name", tk)
        if not w100:
            print("  [경고] latest.json에 watch100 없음 — 글로벌 21~100위 실적 "
                  "감시 불가 (fetch_data 선행 필요)", file=sys.stderr)
    except Exception as e:
        print(f"[warn] watch 목록 실패: {e}", file=sys.stderr)
    return watch


def in_horizon(dstr):
    try:
        dd = datetime.strptime(dstr, "%Y-%m-%d").date()
        return TODAY_D <= dd <= TODAY_D + timedelta(days=HORIZON_DAYS)
    except Exception:
        return False


# ───────────────────────── ① 고정 일정 ─────────────────────────
def load_fixed():
    if not FIXED_PATH.exists():
        return []
    try:
        items = json.loads(FIXED_PATH.read_text(encoding="utf-8")).get("events", [])
        out = [e for e in items if in_horizon(e.get("date", ""))]
        print(f"  [고정] {len(out)}건 (지평 내)")
        return out
    except Exception as e:
        print(f"  [고정] 읽기 실패: {e}", file=sys.stderr)
        return []


# ──────────────── ①-자동: 미국 경제지표 (BLS 공식 iCal) ────────────────
BLS_ICS_URL = "https://www.bls.gov/schedule/news_release/bls.ics"
BLS_WANT = {  # SUMMARY 매칭 키워드 → 한글 표기
    "Consumer Price Index": "미국 CPI 발표",
    "Employment Situation": "미국 고용보고서 발표",
    "Producer Price Index": "미국 PPI 발표",
}


def fetch_bls_ics():
    """BLS 공식 iCal → CPI·고용·PPI 일정 자동 수집. 실패 시 빈 목록."""
    try:
        r = requests.get(BLS_ICS_URL, headers={"User-Agent": UA}, timeout=20)
        if r.status_code != 200:
            print(f"  [BLS] HTTP {r.status_code} — 건너뜀", file=sys.stderr)
            return []
        text = r.text
    except Exception as e:
        print(f"  [BLS] 실패: {e}", file=sys.stderr)
        return []
    out = []
    for block in text.split("BEGIN:VEVENT")[1:]:
        m_dt = re.search(r"DTSTART[^:]*:(\d{8})", block)
        m_sm = re.search(r"SUMMARY[^:]*:(.+)", block)
        if not m_dt or not m_sm:
            continue
        raw = m_dt.group(1)
        dstr = f"{raw[:4]}-{raw[4:6]}-{raw[6:8]}"
        summary = m_sm.group(1).strip()
        for key, label in BLS_WANT.items():
            if key.lower() in summary.lower() and in_horizon(dstr):
                out.append({"date": dstr, "type": "macro",
                            "title": f"{label} — 밤 9:30 KST (BLS)"})
                break
    print(f"  [BLS] 공식 캘린더에서 {len(out)}건 (CPI·고용·PPI)")
    return out


# ───────────────────────── ② 실적발표 (Finnhub) ─────────────────────────
def fetch_earnings(watch):
    key = os.environ.get("FINNHUB_API_KEY", "").strip()
    if not key:
        print("  [실적] FINNHUB_API_KEY 없음 — 건너뜀 (finnhub.io 무료 가입 후 Secrets 등록 시 활성화)")
        return []
    frm = TODAY_D.strftime("%Y-%m-%d")
    to = (TODAY_D + timedelta(days=HORIZON_DAYS)).strftime("%Y-%m-%d")
    out, seen, fail = [], set(), 0
    for sym, name in watch.items():   # 종목별 조회 — 무료 플랜에서 더 안정적
        url = (f"https://finnhub.io/api/v1/calendar/earnings"
               f"?from={frm}&to={to}&symbol={sym}&token={key}")
        try:
            r = requests.get(url, headers={"User-Agent": UA}, timeout=15)
            time.sleep(1.1)   # 무료 60 call/min 준수
            if r.status_code != 200:
                fail += 1
                continue
            rows = r.json().get("earningsCalendar", [])
        except Exception:
            fail += 1
            continue
        for x in rows:
            dstr = x.get("date") or ""
            if in_horizon(dstr) and (sym, dstr) not in seen:
                seen.add((sym, dstr))
                hour = {"bmo": "장전", "amc": "장후", "dmh": "장중"}.get(x.get("hour", ""), "")
                # 다국어 — 화면 문장은 상태(name·ticker·hour 코드)에서 언어별로 다시 만든다(build_site.calendar_view)
                out.append({"date": dstr, "type": "earnings",
                            "title": f"{name} ({sym}) 실적 발표" + (f" · {hour}" if hour else ""),
                            "ticker": sym, "name": name,
                            "hour": x.get("hour", "") if x.get("hour") in ("bmo", "amc", "dmh") else ""})
    print(f"  [실적] 종목별 조회: {len(out)}건 확보 (실패 {fail}/{len(watch)})")
    return out


# ──────────────── ②-보강: 주요 종목 실적일 정조준 검색 ────────────────
EARNINGS_TARGET_MAX = 18   # 정조준 검색 종목 수 (우주 상위 + 잠재 상위)


def _rss_titles(query, lang="en", limit=5):
    q = urllib.parse.quote(query)
    url = (f"https://news.google.com/rss/search?q={q}&hl=ko&gl=KR&ceid=KR:ko" if lang == "ko"
           else f"https://news.google.com/rss/search?q={q}&hl=en-US&gl=US&ceid=US:en")
    try:
        r = requests.get(url, headers={"User-Agent": UA}, timeout=15)
        if r.status_code != 200:
            return []
        root = ET.fromstring(r.text)
        out = []
        for item in root.iter("item"):
            ti = html_mod.unescape((item.findtext("title") or "").strip())
            pub = (item.findtext("pubDate") or "")[:16]
            if ti:
                out.append(f"[{pub}] {ti}")
            if len(out) >= limit:
                break
        return out
    except Exception:
        return []


def earnings_targets():
    """정조준 대상: 지구 TOP 20 + 잠재 (한국 종목 포함)."""
    targets = []
    try:
        d = json.loads(LATEST_PATH.read_text(encoding="utf-8"))
        earth = d["regions"]["earth"]
        stocks = earth.get("stocks", earth) if isinstance(earth, dict) else earth
        for s in (stocks or []):
            targets.append(s.get("name", ""))
        for s in d.get("latent", []):
            targets.append(s.get("name", ""))
    except Exception:
        pass
    seen, out = set(), []
    for n in targets:
        if n and n not in seen:
            seen.add(n); out.append(n)
    return out[:EARNINGS_TARGET_MAX]


_MON = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
_MON_FULL = ["january", "february", "march", "april", "may", "june", "july", "august", "september",
             "october", "november", "december"]


def stated_in_titles(dstr, headlines):
    """추출한 날짜가 그 종목 헤드라인 **제목**에 실제로 쓰여 있는가(발행 시각 머리말 '[Mon, 03 Nov 2026]'은 제외).

    막으려는 것 한 문장: 헤드라인에 없는 날짜가 실적 발표일로 실리는 것. 2026-11-03 실측: 10/28 경 이미 실적을
    낸 Microsoft 가 '11/3 실적 발표'로 공개 브리핑 'D-0' 에 실렸다 — 그날 발행된 기사의 발행 시각을 발표일로 읽은
    것으로 보인다. 프롬프트의 '명시된 경우만'은 검사가 아니다 → 제목 글자로 대조한다(⑱ 숫자 규율과 같은 원리).
    """
    import re as _re
    try:
        y, m, d = (int(x) for x in dstr.split("-"))
    except Exception:
        return False
    mon = f"(?:{_MON_FULL[m - 1]}|{_MON[m - 1]}{'|sept' if m == 9 else ''})\\.?"
    day = f"0?{d}(?:st|nd|rd|th)?"
    pats = [rf"\b{mon}\s+{day}\b", rf"\b{day}\s+{mon}\b", rf"(?<![\d/]){m:d}/0?{d}(?![\d/])|(?<![\d/])0{m}/0?{d}(?![\d/])",
            rf"0?{m}월\s*0?{d}일", rf"{y}-{m:02d}-{d:02d}"]
    for h in headlines or []:
        t = _re.sub(r"^\[[^\]]*\]\s*", "", h or "").lower()
        if any(_re.search(p, t) for p in pats):
            return True
    return False


def fetch_earnings_via_news():
    """종목별 '실적 발표일' 뉴스 검색 → Claude 가 날짜 추출. Finnhub 무관 커버리지."""
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key:
        print("  [실적검색] API 키 없음 — 건너뜀")
        return []
    names = earnings_targets()
    corpus = []
    for name in names:
        kr = bool(re.search(r"[가-힣]", name))
        q = f"{name} 실적 발표 일정" if kr else f"{name} earnings date report"
        titles = _rss_titles(q, lang="ko" if kr else "en", limit=4)
        time.sleep(0.5)
        if titles:
            corpus.append({"stock": name, "headlines": titles})
    print(f"  [실적검색] {len(corpus)}/{len(names)}개 종목 헤드라인 수집")
    if not corpus:
        return []
    prompt = (
        f"오늘은 {TODAY_D.isoformat()} 입니다. 아래는 종목별 최신 뉴스 헤드라인입니다. "
        "각 종목의 **다음 실적 발표 예정일**이 헤드라인에 명시돼 있으면 추출하세요. "
        "규칙: 미래 날짜만, 헤드라인에 날짜가 명시된 경우만, 추측 절대 금지. 없으면 그 종목은 생략. "
        'JSON 배열만: [{"date":"YYYY-MM-DD","stock":"이름","note":"장후 등 부가정보(없으면 빈문자열)"}]\n\n'
        + json.dumps(corpus, ensure_ascii=False)
    )
    try:
        r = claude_models.post(
            "https://api.anthropic.com/v1/messages",
            headers={"x-api-key": api_key, "anthropic-version": "2023-06-01",
                     "content-type": "application/json"},
            json={"model": claude_models.HAIKU, "max_tokens": 2500,
                  "messages": [{"role": "user", "content": prompt}]},
            timeout=120,
        )
        if r.status_code != 200:
            print(f"  [실적검색] API HTTP {r.status_code}", file=sys.stderr)
            return []
        text = "".join(b.get("text", "") for b in r.json().get("content", []))
        i, j = text.find("["), text.rfind("]")
        if i == -1 or j <= i:
            return []
        rows = json.loads(text[i:j + 1])
    except Exception as e:
        print(f"  [실적검색] 실패(무시): {e}", file=sys.stderr)
        return []
    out, dropped = [], []
    heads_of = {c["stock"]: c["headlines"] for c in corpus}
    for x in rows:
        if isinstance(x, dict) and in_horizon(x.get("date", "")) and x.get("stock"):
            if not stated_in_titles(x["date"], heads_of.get(x["stock"])):
                dropped.append(f"{x['stock']} {x['date']}")
                continue
            note = f" · {x['note']}" if x.get("note") else ""
            out.append({"date": x["date"], "type": "earnings",
                        "title": f"{x['stock']} 실적 발표{note}"})
    if dropped:
        print(f"  [실적검색] 제목에 없는 날짜 {len(dropped)}건 버림: {', '.join(dropped[:8])}")
    print(f"  [실적검색] {len(out)}건 확정 추출")
    return out


# ───────────────────────── ③ 뉴스 이벤트 (Claude) ─────────────────────────
def extract_news_events():
    api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
    if not api_key or not RESEARCH_PATH.exists():
        print("  [뉴스이벤트] 키 또는 research.json 없음 — 건너뜀")
        return []
    try:
        research = json.loads(RESEARCH_PATH.read_text(encoding="utf-8"))
    except Exception:
        return []
    arts = []
    for s in research.get("stocks", []):
        for a in s.get("articles", []):
            arts.append({"stock": s.get("name", ""), "title": a.get("title", ""),
                         "summary": " ".join(a.get("summary_ko", []))[:200]})
    if not arts:
        return []
    prompt = (
        f"오늘은 {TODAY_D.isoformat()} 입니다. 아래 기사 목록에서 **미래의 확정된 시장 일정**만 추출하세요 "
        "(실적 발표 예정일, 상장/ADR 상장, 주식 분할, 신제품 발표 행사, 컨퍼런스 등). "
        "규칙: 기사에 날짜가 명시된 미래 일정만. 추측·과거·모호한 것은 제외. 없으면 빈 배열. "
        'JSON 배열만 출력: [{"date":"YYYY-MM-DD","title":"한국어 한 줄","type":"event"}]\\n\\n'
        + json.dumps(arts[:80], ensure_ascii=False)
    )
    try:
        r = claude_models.post(
            "https://api.anthropic.com/v1/messages",
            headers={"x-api-key": api_key, "anthropic-version": "2023-06-01",
                     "content-type": "application/json"},
            json={"model": claude_models.HAIKU, "max_tokens": 3000,
                  "messages": [{"role": "user", "content": prompt}]},
            timeout=120,
        )
        if r.status_code != 200:
            print(f"  [뉴스이벤트] API HTTP {r.status_code}", file=sys.stderr)
            return []
        text = "".join(b.get("text", "") for b in r.json().get("content", []))
        i, j = text.find("["), text.rfind("]")
        if i == -1 or j <= i:
            return []
        events = json.loads(text[i:j + 1])
    except Exception as e:
        print(f"  [뉴스이벤트] 실패(무시): {e}", file=sys.stderr)
        return []
    out = []
    for e in events:
        if isinstance(e, dict) and in_horizon(e.get("date", "")) and e.get("title"):
            out.append({"date": e["date"], "type": "event",
                        "title": str(e["title"])[:120]})
    print(f"  [뉴스이벤트] {len(out)}건 추출")
    return out


# ───────────────────────── main ─────────────────────────
def main():
    print(f"[calendar] 시작 {TODAY.isoformat()}")
    watch = load_watch()
    print(f"  관심종목(미국형 티커) {len(watch)}개")

    events = []
    events += load_fixed()
    events += fetch_bls_ics()
    events += fetch_earnings(watch)
    events += fetch_earnings_via_news()
    events += extract_news_events()

    # 중복 제거 (date+title 유사) 후 날짜순
    seen, dedup = set(), []
    for e in events:
        # 같은 날·같은 유형·첫 단어(종목명) 일치 → 중복 (fixed 와 자동층 병합)
        first_word = e["title"].split()[0].lower() if e["title"].split() else ""
        k = (e["date"], e.get("type", ""), first_word)
        if k not in seen:
            seen.add(k)
            dedup.append(e)
    dedup.sort(key=lambda e: (e["date"], e.get("type", "")))

    out = {"generated_at": TODAY.isoformat(),
           "generated_label": TODAY.strftime("%Y.%m.%d %H:%M"),
           "events": dedup}
    OUT_PATH.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"[OK] calendar.json 저장: {len(dedup)}건 (향후 {HORIZON_DAYS}일)")


if __name__ == "__main__":
    main()
