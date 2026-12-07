#!/usr/bin/env python3
"""
SpaceX 데일리 카드뉴스 (spacex_card) — 하루 한 번, 허브 양식 카드 이미지 앨범을 소장 DM 으로
================================================================================
2026-12-07 선장님 요청: 봇(공시·발사·뉴스 감시 DM) · 허브(SpaceX 페이지) · univertrix.com(무인 탐사선)에 흩어진
SpaceX 소식을 하루 한 번 모아, 특징적인 것만 카드뉴스로 받는다. 양식은 허브(stayhungryasi.com)의 색·서체·구성.

원칙
 ① 새 글을 짓지 않는다 — 카드의 문장은 전부 이미 있는 문장에서 고른다: 탐사 엔진 회차 요약(관문·검증관을 통과해
    게시된 회차의 state.run.summary · run_history), 측정층 사건 제목(event_title 렌더러가 만든 것), 뉴스 감시관 판정
    (claim — 늘 '보도·확인 전'으로 표시), 트리거·발사 일정. 문장 경계에서 자르기만 한다. 숫자를 새로 만들지 않는다
    (개수·D-n·날짜, 사이트와 같은 규칙의 시총 증감만) → API 비용 0, 지어낸 숫자 0(⑱⑲).
 ② 새 소식만 — 이미 카드에 실은 항목(엔진 회차 id · 공시 accn · 뉴스 묶음)은 다시 싣지 않는다. 첫 회차·공백 뒤에도
    WINDOW_DAYS 넘은 옛 소식은 싣지 않는다(밀린 소식으로 카드가 넘치지 않게).
 ③ 조용한 날에도 온다 — 새 소식 0건이면 '조용한 하루' 표지 + 다음에 볼 것. 이 카드가 안 오면 무언가 멈춘 것이다
    (SpaceX 일일 점검이 '카드뉴스 마지막 발송'을 말한다).
 ④ 받는 곳은 소장 DM(TELEGRAM_ALERT_CHAT_ID). 저장소 변수 SPACEX_CARD_CHAT_ID 가 있으면 그쪽. **공개 채널 폴백 없음**
    (TELEGRAM_CHAT_ID 는 읽지 않는다).
 ⑤ 날짜는 보낸 뒤에만 찍는다 — 앨범이 실패하면 글로라도 보내고(사유 표기), 둘 다 실패하면 찍지 않아 다음 full 회차가
    다시 보낸다. 결과는 dm_log 에 남는다('보냈다고 믿는 것'과 '보낸 것'을 가르는 흔적).
 ⑥ 준법 — 권고 목적 문장(i18n_compliance.purpose)·개인 식별 낱말이 든 문장은 카드에서 뺀다. 모든 카드에 출처
    stayhungryasi.com · 기계 생성 · 투자 권유 아님. 엔진 카드에는 관제실과 같은 면책 상자.

실행:
  python scripts/spacex_card.py --due                 # 오늘 보낼 차례인가 (GITHUB_OUTPUT 에 due=true|false)
  python scripts/spacex_card.py --dispatch            # 차례면 spacex-card.yml 실행 요청 (데일리 full 커밋 뒤)
  python scripts/spacex_card.py --render OUT          # 카드만 그린다 (보내지 않음 · 상태 불변) — 로컬 미리보기
  python scripts/spacex_card.py --send [--dry] [--out DIR]
"""
import argparse
import html
import json
import os
import re
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

try:
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
except Exception:
    pass

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
DATA_DIR = ROOT / "data"
STATE_PATH = DATA_DIR / "spacex_card.json"
KST = timezone(timedelta(hours=9))

SEND_FROM_HOUR = 8          # 아침 full(08:10 슬롯) 뒤 첫 회차부터
WINDOW_DAYS = 2             # 이보다 오래된 소식은 '새 소식'으로 싣지 않는다
MAX_ENGINE = 2              # 엔진 회차 카드 상한(최신부터)
MAX_EVENTS = 5
MAX_NEWS = 4
SENT_CAP = 600
W, H, SCALE = 900, 1125, 1.2    # 허브 카드(위기 조기경보·버핏지수)와 같은 4:5 · 1080×1350 으로 저장
OBS_URL = "https://univertrix.com/observatory.html#probe"
CREDIT = "stayhungryasi.com"
DISCLAIMER = "기계 생성 가정 · 투자 권유 아님 · 목표가 아님"
SOURCES = "자료: SEC EDGAR · Launch Library 2 · SpaceX IR · 구글 뉴스(보도) · 무인 탐사선(univertrix.com) · 기계 생성 · 투자 권유 아님"
# 허브 공개 규칙과 같은 낱말 — 카드는 DM 이지만 언젠가 공유될 수 있다
PRIVATE = re.compile(r"하나증권|Centerfield|김광모|광모|대표님|PB 활용|고객 설명|고객용|고객 성향|내부 투자검토|투자위원회|"
                     r"예시 비중|분할 매수|매수할 기회|분할로 사면")
GRADE_KO = {"urgent": "긴급", "major": "중요", "record": "기록"}
GRADE_RANK = {"urgent": 0, "major": 1, "record": 2}
KIND_KO = {"filing": "SEC 공시", "financing": "SEC 공시", "insider": "내부자", "starship": "발사", "launch": "발사",
           "launch_fail": "발사", "competitor": "경쟁 발사", "ir": "IR 보도자료"}
WD = "월화수목금토일"
DM_LOG = []


def now_kst():
    """시계 입구 하나(㉑) — 테스트가 고정할 수 있는 유일한 지점."""
    return datetime.now(KST)


def read_json(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return default


def as_lines(v):
    """요약 칸 → 문장 목록. run_history 에는 목록이 JSON 문자열로 저장된 회차가 있다."""
    if isinstance(v, str):
        s = v.strip()
        if s.startswith("["):
            try:
                v = json.loads(s)
            except Exception:
                return [s]
        else:
            return [s] if s else []
    return [x.strip() for x in (v or []) if isinstance(x, str) and x.strip()]


_SPLIT = re.compile(r"(?<=[.!?])\s+")


def clip(text, limit):
    """문장 경계에서 자른다(완결된 문장만 남긴다). 첫 문장도 안 들어가면 가운뎃점·쉼표 경계에서 자르고 '…'."""
    t = re.sub(r"\s+", " ", (text or "").strip())
    if len(t) <= limit:
        return t
    out = ""
    for s in _SPLIT.split(t):
        if len(out) + len(s) + (1 if out else 0) > limit:
            break
        out = (out + " " + s) if out else s
    if out:
        return out
    cut = t[:limit - 1]
    for sep in (" · ", ", ", " — ", " "):
        i = cut.rfind(sep)
        if i >= limit * 0.5:
            return cut[:i].rstrip(" ,·—") + "…"
    return cut.rstrip() + "…"


def clean(text):
    """권고 목적 문장 · 개인 식별 낱말이 든 문장은 뺀다 → (남은 글, 뺀 문장 수)."""
    from i18n_compliance import purpose, sentences
    keep, drop = [], 0
    for s in sentences(text):
        if purpose(s, "ko") == "advice" or PRIVATE.search(s):
            drop += 1
            continue
        keep.append(s)
    return " ".join(keep), drop


# ── 수집 ──────────────────────────────────────────────────────────────────────

def report_title(rid):
    """보고서 첫 줄 '(36회차 / FCC 궤도 데이터센터 면허 원문 확인)' → (36, 'FCC …'). 없으면 (None, '')."""
    p = ROOT / "agent-research" / "reports" / f"{rid}.md"
    try:
        head = p.read_text(encoding="utf-8").split("\n", 1)[0]
    except Exception:
        return None, ""
    m = re.search(r"\((\d+)회차\s*/\s*(.+)\)\s*$", head)
    if m:
        return int(m.group(1)), m.group(2).strip()
    m = re.search(r"\((\d+)회차", head)
    return (int(m.group(1)) if m else None), ""


def engine_runs(st, since, sent, titles=report_title):
    """게시된 엔진 회차 중 새 것 → 최신부터. 요약은 기록된 것만(새로 짓지 않는다)."""
    run = st.get("run") or {}
    hist = [h for h in st.get("run_history") or [] if isinstance(h, dict) and h.get("run_id")]
    seq = [dict(h) for h in hist]
    if run.get("run_id"):
        cur = next((x for x in seq if x["run_id"] == run["run_id"]), None)
        if cur is None:
            cur = {"run_id": run["run_id"]}
            seq.append(cur)
        for k in ("run_date", "mode", "summary", "run_number"):
            if run.get(k):
                cur[k] = run[k]
    out, prev = [], None
    for h in seq:
        rid = h["run_id"]
        item = None
        if rid not in sent and (h.get("run_date") or "")[:10] >= since:
            num, title = titles(rid)
            lines, dropped = [], 0
            for i, ln in enumerate(as_lines(h.get("summary"))[:3]):
                txt, d = clean(ln)
                dropped += d
                if txt:
                    lines.append(clip(txt, (170, 140, 140)[i]))
            item = {"id": rid, "date": (h.get("run_date") or "")[:10],
                    "mode": "monthly" if re.fullmatch(r"\d{4}-\d{2}", rid) else (h.get("mode") or "event"),
                    "number": h.get("run_number") or num, "title": title,
                    "probs": h.get("probs") or {}, "prev": (prev or {}).get("probs") or {},
                    "pw": h.get("pw_value"), "band": h.get("band") or [], "mid": h.get("mid"),
                    "lines": lines, "dropped": dropped}
        if item:
            out.append(item)
        prev = h
    out.reverse()
    return out


def measured_events(watch, hourly, since, sent):
    """측정층 사건(SEC 공시·내부자·발사·IR) 중 새 것 → 등급순(긴급 → 중요 → 기록), 같은 등급은 최신부터."""
    evs = {}
    for e in list((hourly or {}).get("events") or []) + list((watch or {}).get("events") or []):
        k = e.get("accn") or e.get("id") or e.get("url")
        if not k or k in sent or (e.get("date") or "") < since or k in evs:
            continue
        evs[k] = {"key": k, "date": e.get("date") or "", "form": e.get("form") or "", "title": e.get("title") or "",
                  "grade": e.get("grade") or "record", "kind": e.get("kind") or "", "url": e.get("url") or "",
                  "source": e.get("source") or ""}
    out = sorted(evs.values(), key=lambda x: x["date"], reverse=True)
    out.sort(key=lambda x: GRADE_RANK.get(x["grade"], 2))
    return out


def _toks(s):
    return {w for w in re.findall(r"[0-9A-Za-z가-힣]+", s or "") if len(w) >= 2}


def _same_story(a, b):
    """같은 보도의 다른 표현 — 겹친 낱말이 4개 이상이고 짧은 쪽의 60% 이상(겹침 계수).
    실측: '국방부가 … 접속하기 위해 약 10억 달러' / '… 연결하는 데에만 약 10억 달러' → 5/8."""
    ta, tb = _toks(a), _toks(b)
    shared = len(ta & tb)
    return shared >= 4 and shared / max(1, min(len(ta), len(tb))) >= 0.6


def news_items(news, since, sent):
    """뉴스 감시관 판정(엔진 깨움 · 보도 단계)을 묶음별로 → 깨움 · 발행처 수 · 트리거 연결 · 반복 순.
    같은 회차에 거의 같은 요지(_same_story)는 하나로 — 묶인 키는 함께 '실음'으로 기록된다(covers)."""
    cl = {}
    for d in (news or {}).get("decisions") or []:
        if d.get("action") not in ("wake", "report") or (d.get("date") or "") < since:
            continue
        k = d.get("cluster") or d.get("claim")
        if not k or k in sent:
            continue
        c = cl.setdefault(k, {"key": k, "date": "", "action": "report", "severity": "", "category": "", "claim": "",
                              "publishers": [], "triggers": [], "n": 0, "covers": [k]})
        c["n"] += 1
        if d.get("action") == "wake":
            c["action"] = "wake"
        if (d.get("date") or "") >= c["date"]:
            c.update(date=d.get("date") or "", severity=d.get("severity") or c["severity"],
                     category=d.get("category") or c["category"], claim=d.get("claim") or c["claim"])
        for p in d.get("publishers") or []:
            if p not in c["publishers"]:
                c["publishers"].append(p)
        for t in d.get("triggers") or []:
            if t not in c["triggers"]:
                c["triggers"].append(t)
    ranked = sorted(cl.values(), key=lambda c: (c["action"] == "wake", c["severity"] == "urgent", len(c["publishers"]),
                                                bool(c["triggers"]), c["n"], c["date"]), reverse=True)
    out = []
    for c in ranked:
        txt, _ = clean(c["claim"])
        if not txt:
            continue
        c["claim"] = clip(txt, 96)
        dup = next((o for o in out if _same_story(o["claim"], c["claim"])), None)
        if dup:
            dup["covers"].append(c["key"])
            continue
        out.append(c)
    return out


def launch_when(x):
    p = x.get("precision") or ""
    d = x.get("date") or ""
    if p and p not in ("Second", "Minute", "Hour", "Day"):        # 'Month'·'Quarter 4' — 날짜는 자리표시자다
        return f"{d[:4]} {p.replace('Quarter ', 'Q')}" if p.startswith("Quarter") else f"{d[:7]}(월 단위)"
    return f"{int(d[5:7])}/{int(d[8:10])}" if len(d) >= 10 else d


def upcoming(triggers, watch):
    trs = sorted([t for t in triggers or [] if isinstance(t.get("dday"), int) and t["dday"] >= 0],
                 key=lambda t: t["dday"])[:3]
    rows = [{"when": t.get("when") or f"D-{t['dday']}", "dday": t["dday"], "id": t.get("id") or "",
             "name": clip(t.get("name") or "", 78), "expected": clip(t.get("expected") or "", 46)} for t in trs]
    lw = (watch or {}).get("launches") or {}
    st_ko = {"Go for Launch": "확정", "To Be Confirmed": "미확정", "To Be Determined": "미정", "On Hold": "보류"}
    launches = [{"name": x.get("name") or "", "when": launch_when(x),
                 "status": st_ko.get(x.get("status") or "", x.get("status") or "")}
                for x in [lw.get("starship_next")] + list(lw.get("competitor_next") or [])[:2] if x and x.get("date")]
    return {"triggers": rows, "launches": launches}


def _find_spacex(o):
    if isinstance(o, dict):
        if o.get("name") == "SpaceX" and isinstance(o.get("mc"), (int, float)):
            return o
        for v in o.values():
            r = _find_spacex(v)
            if r:
                return r
    elif isinstance(o, list):
        for v in o:
            r = _find_spacex(v)
            if r:
                return r
    return None


def market(latest, snap_dir=None):
    """사이트와 같은 숫자 — 시총(십억 달러)·세계 순위·기준 스냅샷 대비 증감(build_site.prev_snapshot 와 같은 규칙:
    바로 전날이 아니면 기준일을 밝힌다)."""
    snap_dir = Path(snap_dir or DATA_DIR / "snapshots")
    earth = (((latest or {}).get("regions") or {}).get("earth") or {}).get("stocks") or []
    me = next((s for s in earth if s.get("name") == "SpaceX"), None)
    if not me:
        return None
    rank = next((w.get("rank") for w in (latest or {}).get("watch100") or [] if w.get("name") == "SpaceX"), None)
    asof = (((latest or {}).get("meta") or {}).get("fetched_date") or "")[:10]
    prev = None
    for f in sorted(snap_dir.glob("????-??-??.json")):
        if asof and f.stem < asof:
            prev = f
    out = {"mc": me.get("mc"), "rank": rank, "asof": asof, "pct": None, "base": "", "gap": None}
    if prev:
        p = _find_spacex(read_json(prev, {}))
        if p and p.get("mc"):
            out["pct"] = (me["mc"] / p["mc"] - 1) * 100
            out["gap"] = (date.fromisoformat(asof) - date.fromisoformat(prev.stem)).days if asof else None
            out["base"] = prev.stem
    return out


def collect(now, state, st=None, cockpit=None, watch=None, hourly=None, news=None, latest=None, titles=report_title,
            snap_dir=None):
    """하루 치 묶음 — 판단층·측정층은 읽기만 한다."""
    today = now.date()
    since = (today - timedelta(days=WINDOW_DAYS - 1)).isoformat()
    sent = (state or {}).get("sent") or {}
    if st is None or cockpit is None:
        import agent_report as ar
        import probe_cockpit as pc
        if st is None:
            st = ar.read_state() or {}
        if cockpit is None:
            cockpit = pc.build(ar, today=today, lang="ko")[0]
    watch = read_json(DATA_DIR / "spacex_watch.json", {}) if watch is None else watch
    hourly = read_json(DATA_DIR / "spacex_hourly.json", {}) if hourly is None else hourly
    news = read_json(DATA_DIR / "spacex_news.json", {}) if news is None else news
    latest = read_json(DATA_DIR / "latest.json", {}) if latest is None else latest
    eng_all = engine_runs(st, since, set(sent.get("engine") or []), titles)
    evs_all = measured_events(watch, hourly, since, set(sent.get("events") or []))
    nws_all = news_items(news, since, set(sent.get("news") or []))
    run = cockpit.get("run") or {}
    dg = {
        "date": today.isoformat(), "wd": WD[today.weekday()], "since": since,
        "generated_at": now.isoformat(timespec="minutes"),
        "engine": eng_all[:MAX_ENGINE], "engine_total": len(eng_all),
        "events": [e for e in evs_all if e["grade"] in ("urgent", "major")][:MAX_EVENTS],
        "events_all": evs_all,
        "news": nws_all[:MAX_NEWS], "news_total": len(nws_all),
        "next": upcoming(cockpit.get("triggers"), watch),
        "status": {"engine": run.get("engine") or "", "engine_ok": bool(run.get("engineOk")),
                   "verify": run.get("verify") or [], "audit": run.get("audit") or {},
                   "next_run": run.get("next") or "", "run_id": run.get("id") or ""},
        "market": market(latest, snap_dir),
    }
    dg["counts"] = {"engine": len(eng_all), "events": len(evs_all), "news": len(nws_all),
                    "urgent": sum(1 for e in evs_all if e["grade"] == "urgent"),
                    "major": sum(1 for e in evs_all if e["grade"] == "major")}
    dg["n_new"] = len(eng_all) + len(evs_all) + len(nws_all)
    dg["highlights"] = highlights(dg)
    return dg


def highlights(dg):
    """표지의 '오늘의 핵심' 4줄 — 엔진 회차 → 긴급·중요 공시 → 보도 → 가장 가까운 확인점."""
    hl = []
    for r in dg["engine"]:
        hl.append(("엔진 " + (f"{r['number']}회차" if r.get("number") else r["id"]),
                   r.get("title") or (r["lines"][0] if r["lines"] else r["id"]), "or"))
    for e in dg["events"]:
        hl.append((f"{GRADE_KO.get(e['grade'], '')} · {KIND_KO.get(e['kind'], e['form'] or '사건')}", e["title"],
                   "red" if e["grade"] == "urgent" else "gold"))
    # 엔진을 깨운 보도는 그 엔진 회차가 이미 위에 있다 — 표지에는 아직 확인 전인 보도 1건만
    for n in [n for n in dg["news"] if not (n["action"] == "wake" and dg["engine"])][:1]:
        hl.append(("엔진 깨움" if n["action"] == "wake" else "보도", n["claim"], ""))
    for t in dg["next"]["triggers"][:1]:
        hl.append((t["when"], f"{t['id']} {t['name']}", "green"))
    return [(tag, clip(txt, 74), tone) for tag, txt, tone in hl[:4]]


# ── 카드 HTML ─────────────────────────────────────────────────────────────────

CSS = """
:root{--bg:#0A0C10;--card:#12161E;--card2:#171C26;--line:#1D2330;--line2:#2A3142;--grid:rgba(255,255,255,.028);
--ink:#EEF0F5;--ink2:#C7CCD8;--mute:#A2A9BA;--dim:#7C8499;--or:#F26522;--or2:#FF8A4C;--orbg:#2A1509;
--blue:#2F8FDD;--green:#2EA87A;--red:#FF4438;--gold:#F2B33D;
--sans:"Noto Sans KR","Noto Sans CJK KR","Apple SD Gothic Neo","Malgun Gothic",system-ui,sans-serif;
--mono:"IBM Plex Mono","Noto Sans CJK KR",ui-monospace,monospace;--k:1}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:var(--bg)}
body{width:900px;height:1125px;overflow:hidden;font-family:var(--sans);color:var(--ink);-webkit-font-smoothing:antialiased}
.card{position:relative;width:900px;height:1125px;padding:42px 56px 0;display:flex;flex-direction:column;background:var(--bg);
background-image:linear-gradient(var(--grid) 1px,transparent 1px),linear-gradient(90deg,var(--grid) 1px,transparent 1px);background-size:45px 45px}
.top{display:flex;justify-content:space-between;align-items:center;padding-bottom:18px;border-bottom:1px solid var(--line);
font:600 15px var(--mono);letter-spacing:.26em;color:var(--ink)}
.top .dot{display:inline-block;width:11px;height:11px;border-radius:50%;background:var(--or);margin-right:13px;vertical-align:1px;
box-shadow:0 0 14px rgba(242,101,34,.85)}
.top .pg{color:var(--mute);letter-spacing:.3em}.top .pg b{color:var(--or)}
.main{flex:1;min-height:0;overflow:hidden;padding-top:30px;display:flex;flex-direction:column;gap:calc(var(--k)*20px)}
.eb{font:500 16px var(--mono);letter-spacing:.24em;color:var(--or)}
.hd{font-weight:900;font-size:calc(var(--k)*52px);line-height:1.13;letter-spacing:-.025em;word-break:keep-all}
.hd .l2{color:var(--or);display:block}
.giant{display:flex;align-items:flex-end;gap:24px;flex-wrap:wrap}
.giant .n{font-weight:900;font-size:calc(var(--k)*108px);line-height:.95;letter-spacing:-.035em}
.giant .n small{font-size:.42em;font-weight:800;letter-spacing:-.01em;color:var(--ink2);margin-left:6px}
.giant .lab{font-size:calc(var(--k)*19px);color:var(--ink2);line-height:1.5;padding-bottom:6px}
.giant .lab b{color:var(--ink);font-weight:800}
.up{color:var(--green)}.dn{color:var(--red)}.fl{color:var(--mute)}
.box{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:calc(var(--k)*20px) calc(var(--k)*24px)}
.box h4{font:600 13.5px var(--mono);letter-spacing:.22em;color:var(--mute);margin-bottom:calc(var(--k)*12px)}
ul.ln{list-style:none;display:flex;flex-direction:column;gap:calc(var(--k)*13px)}
ul.ln li{position:relative;padding-left:21px;font-size:calc(var(--k)*20.5px);line-height:1.56;color:var(--ink);word-break:keep-all}
ul.ln li:before{content:"";position:absolute;left:2px;top:.66em;width:7px;height:7px;border-radius:50%;background:var(--or)}
.chip{display:inline-block;font:600 12.5px var(--mono);letter-spacing:.06em;padding:3px 9px;border-radius:6px;border:1px solid var(--line2);
color:var(--ink2);margin-right:8px;vertical-align:3px;white-space:nowrap}
.chip.or{border-color:rgba(242,101,34,.55);color:var(--or2);background:var(--orbg)}
.chip.red{border-color:rgba(255,68,56,.65);color:#FF7A70;background:rgba(255,68,56,.08)}
.chip.gold{border-color:rgba(242,179,61,.6);color:var(--gold);background:rgba(242,179,61,.07)}
.chip.green{border-color:rgba(46,168,122,.6);color:#4FD0A0;background:rgba(46,168,122,.08)}
.row{display:flex;gap:16px;padding:calc(var(--k)*14px) 0;border-top:1px solid var(--line)}
.row:first-of-type{border-top:0;padding-top:0}
.row .when{flex:0 0 92px;font:700 calc(var(--k)*20px) var(--mono);color:var(--or2)}
.row .tx{flex:1;font-size:calc(var(--k)*19.5px);line-height:1.5;word-break:keep-all}
.row .meta{display:block;font:500 13.5px var(--mono);color:var(--dim);margin-top:5px;letter-spacing:.02em;word-break:break-all}
.live{display:flex;align-items:center;gap:12px;font:500 15px var(--mono);color:var(--ink2);flex-wrap:wrap}
.live .b{background:#1B7F57;color:#E8FFF4;font:700 13.5px var(--mono);letter-spacing:.16em;padding:5px 11px;border-radius:5px}
.live .w{color:var(--gold)}
.disc{border:1px solid var(--gold);border-radius:8px;padding:9px 16px;font:700 14.5px var(--mono);color:var(--gold);letter-spacing:.06em}
.prob{display:flex;height:40px;border-radius:9px;overflow:hidden;font:700 16px var(--mono)}
.prob div{display:flex;align-items:center;justify-content:center;color:#0A0C10;gap:6px}
.prob .bu{background:#5FCB8E}.prob .ba{background:var(--gold)}.prob .be{background:#FF6B6B}
.plab{display:flex;justify-content:space-between;font:500 14px var(--mono);color:var(--mute);margin-top:9px}
.note{font-size:calc(var(--k)*16px);color:var(--mute);line-height:1.55}
.tiles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.tile{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:calc(var(--k)*16px) 18px}
.tile .v{font-weight:900;font-size:calc(var(--k)*40px);line-height:1.05;letter-spacing:-.02em}
.tile .v.or{color:var(--or)}
.tile .l{font:500 13px var(--mono);color:var(--mute);letter-spacing:.14em;margin-top:8px}
.quiet{font-size:calc(var(--k)*21px);color:var(--ink2);line-height:1.6}
.ft{border-top:1px solid var(--line);padding:15px 0 22px;margin-top:14px}
.ft .a{display:flex;justify-content:space-between;align-items:center;font-size:17px;color:var(--ink2)}
.ft .a b{font-weight:800;color:var(--ink)}
.ft .a .v{font:600 14px var(--mono);color:#4FD0A0}
.ft .s{font-size:12.5px;color:var(--dim);margin-top:6px;line-height:1.5}
"""

# 허브와 같은 웹 서체(Noto Sans KR 900·IBM Plex Mono) — 못 받으면 러너에 깐 시스템 서체(Noto Sans CJK KR·IBM Plex)로 그린다.
# 실측(2026-12-07 CI 시험 실행): 시스템 Noto CJK 는 Bold 까지라 제목이 허브보다 가늘었다.
FONT_LINK = ('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900'
             '&family=IBM+Plex+Mono:wght@500;600;700&display=block">')
FONTS_READY_JS = "() => Promise.race([document.fonts.ready.then(() => 'ready'), new Promise(r => setTimeout(() => r('timeout'), 8000))])"

FIT_JS = """() => {
  const m = document.querySelector('.main'); let k = 1;
  const over = () => m.scrollHeight > m.clientHeight + 1;
  while (over() && k > 0.72) { k = Math.round((k - 0.03) * 100) / 100; document.documentElement.style.setProperty('--k', k); }
  return {k: k, over: over()};
}"""


def e(s):
    return html.escape(str(s if s is not None else ""), quote=True)


def _verify_line(dg):
    s = dg["status"]
    v, a = s.get("verify") or [], s.get("audit") or {}
    parts = []
    if len(v) == 2:
        parts.append(f"검증 {v[0]}/{v[1]}")
    if a.get("n"):
        parts.append(f"숫자 감사 {a.get('ok', 0)}/{a['n']}")
    return " · ".join(parts)


def _frame(dg, idx, total, main):
    return (f'<!doctype html><html lang="ko"><head><meta charset="utf-8">{FONT_LINK}<style>{CSS}</style></head><body>'
            f'<div class="card"><div class="top"><span><i class="dot"></i>STAY HUNGRY.ASI · SPACEX DAILY</span>'
            f'<span class="pg">CARD <b>{idx}</b>/{total}</span></div>'
            f'<div class="main">{main}</div>'
            f'<div class="ft"><div class="a"><span>출처 <b>{CREDIT}</b></span><span class="v">{e(_verify_line(dg))}</span></div>'
            f'<div class="s">{e(SOURCES)}</div></div></div></body></html>')


def _date_ko(dg):
    d = date.fromisoformat(dg["date"])
    return f"{d.year}.{d.month:02d}.{d.day:02d} ({dg['wd']})"


def _mc_block(m):
    import i18n
    if not m or not isinstance(m.get("mc"), (int, float)):
        return ""
    pct = m.get("pct")
    if isinstance(pct, (int, float)):
        cls = "up" if pct > 0.05 else "dn" if pct < -0.05 else "fl"
        base = "전일 대비" if m.get("gap") == 1 else (f"{int(m['base'][5:7])}/{int(m['base'][8:10])} 대비" if m.get("base") else "")
        chg = f'<span class="{cls}">{base} {pct:+.1f}%</span>'
    else:
        chg = ""
    rank = f"세계 {m['rank']}위" if m.get("rank") else ""
    return (f'<div class="giant"><div class="n">{e(i18n.mc("ko", m["mc"]))}</div>'
            f'<div class="lab"><b>시가총액</b> · {e(rank)}<br>{chg}</div></div>')


def _tiles(dg):
    c = dg["counts"]
    t0 = (dg["next"]["triggers"] or [{}])[0]
    cells = [(f"{c['events']}", "공시·발사", "or" if c["urgent"] or c["major"] else ""),
             (f"{c['engine']}", "엔진 회차", "or" if c["engine"] else ""),
             (f"{c['news']}", "보도 묶음", ""),
             (t0.get("when") or "—", "가까운 확인점", "or" if t0 else "")]
    return '<div class="tiles">' + "".join(
        f'<div class="tile"><div class="v {cls}">{e(v)}</div><div class="l">{e(lab)}</div></div>' for v, lab, cls in cells) + "</div>"


def card_cover(dg, idx, total):
    c = dg["counts"]
    if dg["n_new"]:
        bits = []
        if c["engine"]:
            bits.append(f"엔진 {c['engine']}회차")
        if c["events"]:
            bits.append(f"공시·발사 {c['events']}건")
        if c["news"]:
            bits.append(f"보도 {c['news']}묶음")
        l2 = " · ".join(bits)
    else:
        l2 = "조용한 하루 · 새 소식 0건"
    hl = "".join(f'<li><span class="chip {tone}">{e(tag)}</span>{e(txt)}</li>' for tag, txt, tone in dg["highlights"])
    if not hl:
        hl = '<li>지난 24시간 새 공시·엔진 회차·보도가 없습니다. 감시는 정상 작동 중입니다.</li>'
    s = dg["status"]
    eng = f"엔진 {s['engine']}" if s.get("engine") else ""
    warn = "" if s.get("engine_ok") else ' <span class="w">⚠</span>'
    nxt = f"다음 월간 {int(s['next_run'][5:7])}/{int(s['next_run'][8:10])}" if len(s.get("next_run") or "") >= 10 else ""
    live = " · ".join(x for x in (eng, _verify_line(dg), nxt) if x)
    main = (f'<div class="eb">SPACEX 데일리 관제 · {e(_date_ko(dg))}</div>'
            f'<div class="hd">오늘의 SpaceX<span class="l2">{e(l2)}</span></div>'
            f'{_mc_block(dg.get("market"))}'
            f'<div class="box"><h4>오늘의 핵심</h4><ul class="ln">{hl}</ul></div>'
            f'{_tiles(dg)}'
            f'<div class="live"><span class="b">LIVE</span>{e(live)}{warn}</div>')
    return _frame(dg, idx, total, main)


def _pp(v):
    return round(v * 100) if isinstance(v, (int, float)) else None


def card_engine(dg, r, idx, total):
    p, q = r.get("probs") or {}, r.get("prev") or {}
    bars, lab = "", ""
    if all(isinstance(p.get(k), (int, float)) for k in ("bull", "base", "bear")):
        def seg(k, cls, ko):
            cur, old = _pp(p[k]), _pp(q.get(k))
            d = "" if old is None or cur == old else (f" ▲{cur - old}" if cur > old else f" ▼{old - cur}")
            return f'<div class="{cls}" style="width:{max(cur, 9)}%">{ko} {cur}{d}</div>'
        bars = (f'<div><div class="prob">{seg("bull", "bu", "강세")}{seg("base", "ba", "기본")}{seg("bear", "be", "약세")}</div>')
        same = all(_pp(p[k]) == _pp(q.get(k)) for k in ("bull", "base", "bear")) if q else None
        chg = "직전 회차와 같음" if same else ("직전 회차 대비 변화" if same is False else "")
        val = []
        if r.get("pw") is not None:
            val.append(f"확률가중 ${r['pw']}")
        if len(r.get("band") or []) == 2:
            val.append(f"밴드 ${r['band'][0]}~${r['band'][1]}")
        if r.get("mid") is not None:
            val.append(f"중심 ${r['mid']}")
        lab = f'<div class="plab"><span>시나리오 확률 · {e(chg)}</span><span>{e(" · ".join(val))}</span></div></div>'
    num = f"{r['number']}회차" if r.get("number") else ""
    kind = "월간 회차" if r["mode"] == "monthly" else "사건 회차"
    title = r.get("title") or (r["lines"][0][:40] if r["lines"] else r["id"])
    lines = "".join(f"<li>{e(x)}</li>" for x in r["lines"]) or "<li>요약이 기록되지 않은 회차입니다 — 관제실 보고서를 보세요.</li>"
    main = (f'<div class="eb">무인 탐사선 · {e(" · ".join(x for x in (num, kind) if x))}</div>'
            f'<div class="hd">{e(title)}<span class="l2">{e(r["date"])} · 게시</span></div>'
            f'{bars}{lab}'
            f'<div class="box"><h4>이번 회차에 바뀐 것</h4><ul class="ln">{lines}</ul></div>'
            f'<div class="disc">{e(DISCLAIMER)}</div>'
            f'<div class="note">보고서 전문 · 근거 출처: univertrix.com/observatory.html#probe</div>')
    return _frame(dg, idx, total, main)


def card_events(dg, idx, total):
    c = dg["counts"]
    rec = c["events"] - c["urgent"] - c["major"]
    rows = "".join(
        f'<div class="row"><div class="when">{e(ev["date"][5:].replace("-", "/"))}</div><div class="tx">'
        f'<span class="chip {"red" if ev["grade"] == "urgent" else "gold"}">{e(GRADE_KO.get(ev["grade"], ""))}</span>'
        f'<span class="chip">{e(KIND_KO.get(ev["kind"], ev["form"] or "사건"))}</span>{e(clip(ev["title"], 80))}'
        f'<span class="meta">{e(" · ".join(x for x in (ev["form"], ev["source"]) if x))}</span></div></div>'
        for ev in dg["events"])
    main = (f'<div class="eb">측정층 · 공시 · 내부자 · 발사 · IR</div>'
            f'<div class="hd">새 공시·발사 {c["events"]}건<span class="l2">긴급 {c["urgent"]} · 중요 {c["major"]} · 기록 {rec}</span></div>'
            f'<div class="box"><h4>긴급·중요 (원문 링크는 봇 DM·관제실)</h4>{rows}</div>'
            f'<div class="note">긴급·중요 사건은 감지 즉시 탐사 엔진을 깨웁니다. 기록 등급은 개수만 셉니다.</div>')
    return _frame(dg, idx, total, main)


def card_news(dg, idx, total):
    rows = []
    for n in dg["news"]:
        tag = '<span class="chip or">엔진 깨움</span>' if n["action"] == "wake" else '<span class="chip">보도 단계</span>'
        cat = f'<span class="chip">{e(n["category"])}</span>' if n.get("category") else ""
        pubs = n["publishers"]
        meta = " · ".join(x for x in (
            n["date"][5:].replace("-", "/"),
            f"발행처 {len(pubs)}곳: " + ", ".join(pubs[:3]) + (" 외" if len(pubs) > 3 else ""),
            ("트리거 " + " ".join(n["triggers"][:3])) if n["triggers"] else "") if x)
        rows.append(f'<div class="row"><div class="tx">{tag}{cat}{e(n["claim"])}<span class="meta">{e(meta)}</span></div></div>')
    more = dg["news_total"] - len(dg["news"])
    main = (f'<div class="eb">뉴스 감시관 · 보도 레이더</div>'
            f'<div class="hd">보도 {dg["news_total"]}묶음<span class="l2">확인 전 — 판단 근거 아님</span></div>'
            f'<div class="box"><h4>중대 판정 · 발행처 많은 순{e(f" (외 {more}묶음)" if more > 0 else "")}</h4>{"".join(rows)}</div>'
            f'<div class="note">보도는 확인 대상입니다. 탐사 엔진이 1차 원천(SEC·회사 발표·발사 기록)으로 확인한 것만 판단층에 들어갑니다 — 같은 사건을 엔진이 이미 확인했을 수 있으니 판단은 엔진 카드·관제실 기준으로.</div>')
    return _frame(dg, idx, total, main)


def card_next(dg, idx, total):
    nx = dg["next"]
    trs = nx["triggers"]
    giant = ""
    if trs:
        t = trs[0]
        giant = (f'<div class="giant"><div class="n">{e(t["when"])}</div>'
                 f'<div class="lab"><b>{e(t["id"])}</b> · 가장 가까운 확인점<br>{e(t["expected"])}</div></div>')
    rows = "".join(f'<div class="row"><div class="when">{e(t["when"])}</div><div class="tx">{e(t["id"])} {e(t["name"])}'
                   f'<span class="meta">{e(t["expected"])}</span></div></div>' for t in trs)
    lrows = "".join(f'<div class="row"><div class="when">발사</div><div class="tx">{e(x["name"])}'
                    f'<span class="meta">{e(x["when"])}{(" · " + e(x["status"])) if x["status"] else ""}</span></div></div>'
                    for x in nx["launches"])
    main = (f'<div class="eb">확인점 · 발사 일정</div>'
            f'<div class="hd">다음에 볼 것<span class="l2">탐사 엔진이 날짜를 기다리는 것</span></div>'
            f'{giant}'
            + (f'<div class="box"><h4>트리거</h4>{rows}</div>' if rows else "")
            + (f'<div class="box"><h4>다가오는 발사</h4>{lrows}</div>' if lrows else "")
            + f'<div class="note">전체 관제실 · 보고서: univertrix.com/observatory.html#probe</div>')
    return _frame(dg, idx, total, main)


def build_cards(dg):
    """→ [(이름, html)] — 표지 · 엔진 회차(≤2) · 공시·발사(있으면) · 보도(있으면) · 다음에 볼 것."""
    plan = [("cover", None)] + [("engine", r) for r in dg["engine"]]
    if dg["events"]:
        plan.append(("events", None))
    if dg["news"]:
        plan.append(("news", None))
    plan.append(("next", None))
    total, out = len(plan), []
    for i, (kind, arg) in enumerate(plan, 1):
        if kind == "cover":
            out.append((f"{i}_cover", card_cover(dg, i, total)))
        elif kind == "engine":
            out.append((f"{i}_engine_{arg['id']}", card_engine(dg, arg, i, total)))
        elif kind == "events":
            out.append((f"{i}_events", card_events(dg, i, total)))
        elif kind == "news":
            out.append((f"{i}_news", card_news(dg, i, total)))
        else:
            out.append((f"{i}_next", card_next(dg, i, total)))
    return out


def render(cards, out_dir):
    """Playwright(Chromium)로 1080×1350 PNG. 넘치면 본문 글자를 줄이고(최소 0.72배), 그래도 넘치면 경고를 남긴다."""
    from playwright.sync_api import sync_playwright
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths, warns = [], []
    with sync_playwright() as p:
        br = p.chromium.launch()
        pg = br.new_page(viewport={"width": W, "height": H}, device_scale_factor=SCALE)
        for name, doc in cards:
            pg.set_content(doc, wait_until="load", timeout=30000)
            fonts = pg.evaluate(FONTS_READY_JS)
            # document.fonts.check 는 받을 서체가 없으면(스타일시트 차단) 참을 돌려준다 — 실제로 받은 서체 면을 센다
            webfont = pg.evaluate("() => [...document.fonts].some(f => f.family.replace(/[\"']/g, '') === 'Noto Sans KR'"
                                  " && f.status === 'loaded')")
            fit = pg.evaluate(FIT_JS)
            if fit.get("over"):
                warns.append(f"{name}: 최소 글자에서도 넘침")
            fam = pg.evaluate("() => getComputedStyle(document.querySelector('.hd')).fontFamily")
            path = out_dir / f"{name}.png"
            pg.locator(".card").screenshot(path=str(path))
            paths.append(path)
            if os.environ.get("CARD_PREVIEW_LOG") == "1":       # 시험 실행 전용 — CI 가 그린 그림을 로그로 실측(아티팩트를 못 받는 곳에서)
                import base64
                b64 = base64.b64encode(pg.locator(".card").screenshot(type="jpeg", quality=50, scale="css")).decode()
                for i in range(0, len(b64), 4000):
                    print(f"PREVIEW {name} {i // 4000} {b64[i:i + 4000]}")
            print(f"[카드] {path.name} · 글자 {fit.get('k')}배 · 서체 {fam[:24]} · 웹서체 {'적용' if webfont else '못 받음(시스템 서체)'} · {fonts}")
        br.close()
    for w in warns:
        print(f"[카드] ⚠️ {w}")
    return paths, warns


# ── 글 (캡션 · 글 판) ─────────────────────────────────────────────────────────

def _t(s):
    return html.escape(s or "", quote=False)


def caption_text(dg):
    d = date.fromisoformat(dg["date"])
    head = f"🛰 <b>SpaceX 데일리 — {d.month}/{d.day}({dg['wd']})</b>"
    lines = [head]
    for tag, txt, _ in dg["highlights"]:
        lines.append(f"· [{_t(tag)}] {_t(txt)}")
    if not dg["highlights"]:
        lines.append("· 새 소식 없음 — 감시 정상")
    lines.append(f"관제실 {OBS_URL}")
    lines.append(f"출처 {CREDIT} · 기계 생성 · 투자 권유 아님")
    cap = "\n".join(lines)
    return cap if len(cap) <= 1000 else cap[:990] + "…"


def text_digest(dg, reason):
    """카드 이미지를 못 만들었거나 못 보냈을 때의 글 판 — 같은 묶음, 같은 문장."""
    out = [caption_text(dg).split("\n")[0], f"(카드 이미지 대신 글로 보냅니다 — {_t(reason or '사유 미상')[:160]})", ""]
    for r in dg["engine"]:
        out.append(f"<b>엔진 {_t(str(r.get('number') or r['id']))}회차 · {_t(r.get('title') or '')}</b>")
        out += [f"· {_t(x)}" for x in r["lines"]]
    if dg["events"]:
        out.append("<b>공시·발사</b>")
        out += [f"· [{GRADE_KO.get(x['grade'], '')}] {_t(x['date'])} {_t(x['title'])}" for x in dg["events"]]
    if dg["news"]:
        out.append("<b>보도(확인 전)</b>")
        out += [f"· {_t(x['claim'])} ({len(x['publishers'])}곳)" for x in dg["news"]]
    if dg["next"]["triggers"]:
        out.append("<b>다음에 볼 것</b>")
        out += [f"· {_t(t['when'])} {_t(t['id'])} {_t(t['name'])}" for t in dg["next"]["triggers"]]
    out.append(f"\n관제실 {OBS_URL}\n출처 {CREDIT} · 기계 생성 · 투자 권유 아님")
    s = "\n".join(out)
    return s if len(s) <= 4000 else s[:3990] + "…"


# ── 발송 ──────────────────────────────────────────────────────────────────────

def destination():
    """(token, chat, 이름) — 소장 DM 전용(변수 SPACEX_CARD_CHAT_ID 가 있으면 그쪽). TELEGRAM_CHAT_ID(공개)는 읽지 않는다."""
    token = os.environ.get("TELEGRAM_BOT_TOKEN", "").strip()
    chat = os.environ.get("SPACEX_CARD_CHAT_ID", "").strip()
    name = "SPACEX_CARD_CHAT_ID"
    if not chat:
        chat, name = os.environ.get("TELEGRAM_ALERT_CHAT_ID", "").strip(), "소장 DM"
    return token, chat, name


def send_album(token, chat, paths, caption):
    import requests
    media, files = [], {}
    for i, p in enumerate(paths[:10]):
        k = f"c{i}"
        m = {"type": "photo", "media": f"attach://{k}"}
        if i == 0:
            m.update(caption=caption, parse_mode="HTML")
        media.append(m)
        files[k] = (Path(p).name, Path(p).read_bytes(), "image/png")
    for attempt in (1, 2):
        try:
            r = requests.post(f"https://api.telegram.org/bot{token}/sendMediaGroup",
                              data={"chat_id": chat, "media": json.dumps(media, ensure_ascii=False)}, files=files, timeout=90)
            body = r.json() if r.headers.get("content-type", "").startswith("application/json") else {}
        except Exception as ex:
            return False, f"{type(ex).__name__}"
        if r.status_code == 200 and body.get("ok"):
            return True, ""
        retry = ((body.get("parameters") or {}).get("retry_after"))
        if r.status_code == 429 and attempt == 1 and isinstance(retry, int) and retry <= 30:
            import time
            time.sleep(retry + 1)
            continue
        return False, f"HTTP {r.status_code} {str(body.get('description') or '')[:120]}"
    return False, "재시도 실패"


def send_text(token, chat, text):
    import requests
    try:
        r = requests.post(f"https://api.telegram.org/bot{token}/sendMessage",
                          data={"chat_id": chat, "text": text, "parse_mode": "HTML", "disable_web_page_preview": "true"},
                          timeout=30)
        ok = r.status_code == 200 and (r.json() or {}).get("ok")
        return bool(ok), ("" if ok else f"HTTP {r.status_code}")
    except Exception as ex:
        return False, type(ex).__name__


def is_due(state, now, force=False):
    if force:
        return True, "강제 실행"
    if now.hour < SEND_FROM_HOUR:
        return False, f"{SEND_FROM_HOUR}시 전"
    if (state or {}).get("sent_date") == now.date().isoformat():
        return False, "오늘 이미 보냈다"
    return True, "오늘 차례"


def mark_sent(state, dg, now, mode, n_cards):
    sent = dict((state or {}).get("sent") or {})

    def add(k, keys):
        cur = [x for x in sent.get(k) or [] if x not in keys]
        sent[k] = (cur + list(keys))[-SENT_CAP:]
    add("engine", [r["id"] for r in dg["engine"]])
    add("events", [x["key"] for x in dg["events_all"]])
    add("news", [k for n in dg["news"] for k in n["covers"]])
    state.update(schema=1, sent_date=now.date().isoformat(), sent_at=now.isoformat(timespec="minutes"), mode=mode,
                 cards=n_cards, counts=dg["counts"], sent=sent)
    return state


def save_state(state):
    state["dm_log"] = ((state.get("dm_log") or []) + DM_LOG)[-30:]
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def run_send(now=None, out_dir="_card", dry=False, force=False, renderer=render, album=send_album, texter=send_text,
             collector=collect):
    now = now or now_kst()
    state = read_json(STATE_PATH, {}) or {}
    ok_due, why = is_due(state, now, force)
    if not ok_due:
        print(f"[카드] 보낼 차례 아님 — {why}")
        return 0
    dg = collector(now, state)
    cards = build_cards(dg)
    pngs, warns, render_err = [], [], None
    try:
        pngs, warns = renderer(cards, out_dir)
    except Exception as ex:
        render_err = f"카드 렌더 실패({type(ex).__name__})"
        print(f"[카드] {render_err}: {str(ex)[:300]}", file=sys.stderr)
    cap = caption_text(dg)
    print(f"[카드] 새 소식 {dg['n_new']}건 · 카드 {len(cards)}장\n{cap}")
    if dry:
        print("[카드] 시험 실행 — 보내지 않음 · 상태 불변")
        return 0
    token, chat, dest = destination()
    at = now.isoformat(timespec="minutes")
    if not token or not chat:
        print("[카드] 수신처 미등록 — 발송 생략(공개 채널 폴백 없음)")
        DM_LOG.append({"at": at, "ok": False, "why": "unregistered"})
        save_state(state)
        return 1
    ok, mode, why = False, None, render_err
    if pngs and not render_err:
        ok, why = album(token, chat, pngs, cap)
        mode = "cards" if ok else None
        DM_LOG.append({"at": at, "ok": ok, "mode": "cards", "n": len(pngs), "why": why or None, "dest": dest})
    if not ok:
        ok, why2 = texter(token, chat, text_digest(dg, why))
        mode = "text" if ok else None
        DM_LOG.append({"at": at, "ok": ok, "mode": "text", "why": why2 or None, "dest": dest})
    if ok:
        mark_sent(state, dg, now, mode, len(pngs) if mode == "cards" else 0)
        if warns:
            state["render_warn"] = warns
        else:
            state.pop("render_warn", None)
        print(f"[카드] 발송 완료({mode}) → {dest}")
    else:
        print("[카드] 발송 실패 — 날짜를 찍지 않는다(다음 full 회차가 다시 보낸다)", file=sys.stderr)
    save_state(state)
    return 0 if ok else 1


def dispatch(now=None):
    """데일리 full 커밋 뒤 — 차례면 spacex-card.yml 실행 요청(차례가 아니면 조용히)."""
    ok, why = is_due(read_json(STATE_PATH, {}), now or now_kst())
    if not ok:
        print(f"[카드] 발사 안 함 — {why}")
        return False
    repo, tok = os.environ.get("GITHUB_REPOSITORY", "").strip(), os.environ.get("GITHUB_TOKEN", "").strip()
    if not (repo and tok):
        print("[카드] 저장소·토큰 없음 — 생략")
        return False
    import requests
    try:
        r = requests.post(f"https://api.github.com/repos/{repo}/actions/workflows/spacex-card.yml/dispatches",
                          headers={"Authorization": "Bearer " + tok, "Accept": "application/vnd.github+json"},
                          json={"ref": "main"}, timeout=30)
    except Exception as ex:
        print(f"[카드] 실행 요청 실패({type(ex).__name__})")
        return False
    print(f"[카드] spacex-card 실행 요청 HTTP {r.status_code} — {why}")
    return r.status_code in (200, 204)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--due", action="store_true")
    ap.add_argument("--dispatch", action="store_true")
    ap.add_argument("--render", metavar="OUT")
    ap.add_argument("--send", action="store_true")
    ap.add_argument("--dry", action="store_true")
    ap.add_argument("--out", default="_card")
    a = ap.parse_args(argv)
    force = os.environ.get("CARD_FORCE", "").strip().lower() == "true"
    if a.due:
        ok, why = is_due(read_json(STATE_PATH, {}), now_kst(), force)
        print(f"[카드] due={str(ok).lower()} — {why}")
        out = os.environ.get("GITHUB_OUTPUT")
        if out:
            with open(out, "a", encoding="utf-8") as f:
                f.write(f"due={str(ok).lower()}\n")
        return 0
    if a.dispatch:
        dispatch()
        return 0
    if a.render:
        dg = collect(now_kst(), read_json(STATE_PATH, {}) or {})
        render(build_cards(dg), a.render)
        print(caption_text(dg))
        return 0
    if a.send:
        return run_send(out_dir=a.out, dry=a.dry, force=force)
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
