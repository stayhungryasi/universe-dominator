#!/usr/bin/env python3
"""
SpaceX 관제실 v2 (probe_cockpit) — "한 화면에 판단, 클릭 한 번에 근거"
================================================================================
무인 탐사선 탭을 '한 줄로 쌓인 보고서'에서 관제실로 바꾼다. 정보는 하나도 버리지 않고
위계와 진입 경로만 바꾼다(2026-10-23).

  첫 화면(관제판) — 이 모듈이 **빌드 시점에 정적 HTML** 로 그린다(무JS 에서도 읽힌다)
      상태줄 · ① 가격 vs 가정 가치 · ② 이번 회차에 바뀐 것 · ③ 5축 진척 · ④ KPI · ⑤ 다음에 볼 것
  패널 7종·서랍·검색 — observatory-template 의 IIFE(PC)가 PROBE_DATA 로 그린다

헌법: 클라이언트 fetch 금지. 판단층(agent-research)은 읽기만. 보고서 본문은 준법 필터
(agent_report.sanitize)를 통과한 HTML 만 싣는다. 화면에 기계 키를 내보내지 않는다 —
축은 state.axes 의 한글 이름에서 짧은 이름만, 원장 키는 상태 사전으로 번역한다.
PROBE_DATA ≤ 400KB (보고서 섹션 HTML 은 별도 덩어리 probe_reports 로).
"""
import json
import re
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

HERE = Path(__file__).parent.parent
DATA_DIR = HERE / "data"
AR_DIR = HERE / "agent-research"
KST = timezone(timedelta(hours=9))

STATUSES = ("달성", "달성(조기)", "진행", "미달", "미판정")
STATUS_CLS = {"달성": "done", "달성(조기)": "early", "진행": "prog", "미달": "miss", "미판정": "wait"}
# 화면 상태 — 판정 상태(STATUSES)에서 생성한다. '진행'인데 진척 100% · 판정 연도 전이면 '현재 충족'으로 따로 보인다
MET = "현재 충족(판정 연도 전)"
SHOWN = ("달성", "달성(조기)", MET, "진행", "미달", "미판정")


def shown_status(status, pct, year, today):
    """판정 상태 + 진척 + 판정 연도 → 화면 상태. 번역 매핑이 아니라 상태에서 만든다(CLAUDE.md 규칙 8)."""
    try:
        before = int(year) > today.year
    except (TypeError, ValueError):
        before = False
    if status == "진행" and pct is not None and pct >= 1.0 and before:
        return MET
    return status
RUN_KO = {"success": "정상", "failure": "실패", "cancelled": "취소", "timed_out": "시간 초과"}
SRC_STATE_KO = {"ok": "정상", "zero": "새 글 없음", "decode_fail": "디코딩 실패",
                "http_error": "요청 실패", "timeout": "응답 지연"}
EVENT_KIND_KO = {"earnings": "실적", "contract": "계약", "financing": "조달", "report": "정기 공시",
                 "filing": "공시", "starship": "발사", "ir": "보도자료", "essay": "동행 에세이",
                 "withdraw": "철회·정정", "insider": "내부자 거래", "launch": "발사", "launch_fail": "발사 실패",
                 "competitor": "경쟁 발사"}
PANELS = [("milestones", "이정표 매트릭스"), ("events", "사건"), ("fin", "재무·KPI"),
          ("scen", "시나리오·가치"), ("report", "보고서"), ("changelog", "변화 이력"),
          ("sources", "출처")]
MARK = "univertrix.com"

# 판정 상태(원장의 한국어 상태값) → 화면 상태 id. 화면 이름은 카탈로그(pc.st.*)가 언어별로 만든다
SHOWN_CLS = dict(STATUS_CLS, **{MET: "met"})
TRIGGER_STATUS_ID = {"대기": "pending"}


def L(lang, key, **p):
    """카탈로그 문장(i18n.t) — 관제판·PROBE_DATA 의 화면 문구는 전부 여기서 나온다."""
    import i18n
    return i18n.t(lang, key, **p)


def C(lang, s):
    """콘텐츠(탐사 원장 문장) — 번역 전 원문이 한국어면 다른 언어 화면에서 원문 표식을 단다."""
    import i18n
    return i18n.pending_inline(lang, esc(s))


def axis_label(lang, axes, key):
    """축 화면 이름 — ko 는 원장 이름의 짧은 꼴, 다른 언어는 축 머리글자(A~E)에서 카탈로그로."""
    if lang == "ko":
        return short_axis(axes, key)
    return L(lang, "pc.axis." + (key or "?")[:1].upper())


def esc(t):
    return (str("" if t is None else t).replace("&", "&amp;").replace("<", "&lt;")
            .replace(">", "&gt;").replace('"', "&quot;"))


def read_json(p, default):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except Exception:
        return default


# ────────────────────────────────────────────────────────────────
# 표기 — 한국어 단위, 결측은 '—' (0 으로 채우지 않는다)
# ────────────────────────────────────────────────────────────────

def usd_m_ko(v, digits=1):
    """백만 달러 → '$145.8억' · '−$99.6억' · '$1.2조'."""
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return "—"
    sign = "−" if v < 0 else ""
    a = abs(v)
    if a >= 1_000_000:
        return f"{sign}${a / 1_000_000:,.{digits}f}조"
    return f"{sign}${a / 100:,.{digits}f}억"


def man_ko(million):
    """백만 명 → '1,360만'."""
    if not isinstance(million, (int, float)):
        return "—"
    return f"{million * 100:,.0f}만"


def num_ko(v, unit=""):
    if not isinstance(v, (int, float)) or isinstance(v, bool):
        return "—"
    if unit == "만 명":
        return f"{v:,.0f}만 명"
    s = f"{v:,.0f}" if abs(v) >= 100 or float(v).is_integer() else f"{v:,.1f}"
    return s + (" " + unit if unit else "")


def short_axis(axes, key):
    """'축 A — Starlink(Connectivity)' → 'Starlink' · 'AI / 컴퓨트(SI)' → 'AI 컴퓨트'."""
    v = (axes or {}).get(key) if isinstance(axes, dict) else None
    if isinstance(v, dict):
        v = v.get("ko") or v.get("name")
    fallback = {"A": "Starlink", "B": "Starship", "C": "AI 컴퓨트", "D": "재무", "E": "외부"}
    if not isinstance(v, str) or not v.strip():
        return fallback.get((key or "?")[:1].upper(), "기타")
    s = re.sub(r"^\s*축\s*[A-E]\s*[—\-–:]\s*", "", v)
    s = re.sub(r"\s*\(.*$", "", s)
    s = re.sub(r"\s*/\s*", " ", s).strip()
    return s or fallback.get(key[:1].upper(), "기타")


def kst_today():
    return datetime.now(KST).date()


def mmdd(d):
    try:
        return f"{int(d[5:7])}/{int(d[8:10])}"
    except (TypeError, ValueError, IndexError):
        return "—"


# ────────────────────────────────────────────────────────────────
# 데이터 조립
# ────────────────────────────────────────────────────────────────

def meanings_from_reports(files, axes_keys):
    """PHASE 2 표(연도 | 이정표 | 달성 시 의미 | 미달 시 의미 | 확인 방법)에서 의미를 뽑는다.

    표는 축 순서대로 나온다(9월 보고서). 축 안에서 연도가 같고 낱말이 가장 많이 겹치는
    이정표에 붙인다. 못 찾으면 비운다 — 화면은 '—'.
    """
    out = {}
    for f in files:
        md = f.read_text(encoding="utf-8")
        tables, cur = [], None
        for ln in md.splitlines():
            s = ln.strip()
            if s.startswith("|") and "달성 시 의미" in s:
                cur = []
                tables.append(cur)
                continue
            if cur is not None:
                if s.startswith("|"):
                    if not re.fullmatch(r"\|[\s:\-|]+\|?", s):
                        cur.append([c.strip() for c in s.strip("|").split("|")])
                else:
                    cur = None
        if len(tables) < len(axes_keys):
            continue
        for ax, rows in zip(axes_keys, tables):
            for r in rows:
                if len(r) >= 5:
                    out.setdefault(ax, []).append({"year": re.sub(r"\D", "", r[0])[:4],
                                                   "text": re.sub(r"\*\*", "", r[1]),
                                                   "hit": r[2], "miss": r[3], "method": r[4],
                                                   "src": f.stem})
        if out:
            break
    return out


def _tok(s):
    return set(re.findall(r"[A-Za-z]{2,}|[가-힣]{2,}|\d[\d,.]*", s or ""))


def attach_meaning(m, meanings):
    cands = [r for r in meanings.get((m.get("axis") or "?")[:1].upper(), []) if r["year"] == str(m.get("year"))]
    if not cands:
        return None
    t = _tok(m.get("statement"))
    return max(cands, key=lambda r: len(t & _tok(r["text"])))


def milestone_rows(st, ar, meanings, today=None, lang="ko"):
    axes = st.get("axes") or {}
    out = []
    for m in st.get("milestones") or []:
        if not isinstance(m, dict):
            continue
        parts = []
        for p in ar.milestone_parts(m):
            pp = ar.part_pct(p)
            parts.append({"label": p.get("label", ""), "cur": p.get("current_num"),
                          "tgt": p.get("target_num"), "unit": p.get("unit", ""), "op": p.get("op", ">="),
                          "pct": None if pp is None else round(pp, 3), "reason": p.get("reason", "")})
        pct = ar.milestone_pct(m)
        shown = shown_status(m.get("status", "미판정"), pct, m.get("year"), today or kst_today())
        pg = m.get("progress") if isinstance(m.get("progress"), dict) else {}
        mean = attach_meaning(m, meanings) or {}
        out.append({
            # 축은 머리글자(A~E)로만 싣는다 — 'A_starlink' 같은 기계 키를 페이지 소스에도 남기지 않는다
            "id": m.get("id", ""), "axis": (m.get("axis") or "?")[:1].upper(),
            "axisKo": axis_label(lang, axes, m.get("axis", "")),
            "year": m.get("year"), "text": m.get("statement", ""), "status": m.get("status", "미판정"),
            "shown": shown, "cls": "met" if shown == MET else STATUS_CLS.get(m.get("status"), "wait"),
            "pct": None if pct is None else round(pct, 3), "parts": parts,
            "cur": pg.get("current"), "tgt": pg.get("target"), "unit": pg.get("unit", ""),
            "asof": pg.get("asof", ""), "source": pg.get("source") or m.get("source", ""),
            "reason": m.get("progress_reason", ""),
            "hit": mean.get("hit", ""), "miss": mean.get("miss", ""), "method": mean.get("method", ""),
            "meaningSrc": mean.get("src", ""),
            "history": [{"run": h.get("run_id"), "status": h.get("status"),
                         "cls": STATUS_CLS.get(h.get("status"), "")}
                        for h in m.get("status_history") or [] if isinstance(h, dict)],
        })
    return out


def axis_rows(st, ms, lang="ko"):
    axes = st.get("axes") or {}
    keys = list(axes.keys()) if isinstance(axes, dict) and axes else sorted({m["axis"] for m in ms})
    out = []
    for full in keys:
        k = full[:1].upper()
        mine = [m for m in ms if m["axis"] == k]
        nums = [m["pct"] for m in mine if m["pct"] is not None]
        counts = {s: sum(1 for m in mine if m["shown"] == s) for s in SHOWN}
        measured = [m for m in mine if m["pct"] is not None]
        # 축 전체가 '현재 충족' — 측정된 이정표가 전부 판정 연도 전 100% 일 때만(진행과 구분)
        all_met = bool(measured) and all(m["shown"] == MET for m in measured)
        out.append({"key": k, "ko": axis_label(lang, axes, full), "n": len(mine), "measured": len(nums),
                    "avg": round(sum(nums) / len(nums), 3) if nums else None, "counts": counts,
                    "met": all_met})
    return out


def kpi_series(kpi_doc, st, lang="ko"):
    """KPI 행 — 공시 재무(기계, spacex_kpi.json)는 기계 우선, 운영 KPI 는 탐사 값(state.kpi_history)."""
    qs = list(reversed(((kpi_doc or {}).get("auto") or {}).get("quarters") or []))    # 오래된 → 최신
    hist = {h.get("quarter"): h for h in st.get("kpi_history") or [] if isinstance(h, dict)}

    def qlabel(q):
        if q.get("quarter"):
            return q["quarter"]
        try:
            e = datetime.strptime(q["end"], "%Y-%m-%d")
            return f"{(e.month - 1) // 3 + 1}Q{str(e.year)[2:]}"
        except Exception:
            return q.get("end", "")
    cols = [qlabel(q) for q in qs]
    for h in sorted(hist.values(), key=lambda h: h.get("period_end", "")):
        if h.get("quarter") not in cols:
            cols.append(h["quarter"])
    cols = sorted(set(cols), key=lambda c: (int("20" + c[-2:]) if c[-2:].isdigit() else 0, c[0]))[-8:]
    by_q = {qlabel(q): q for q in qs}

    MACH = [("revenue", "매출", "revenue_usd_m", "usd"), ("op", "영업이익", "operating_income_usd_m", "usd"),
            ("ni", "순이익", "net_income_usd_m", "usd"), ("ocf", "영업현금흐름", "ocf_usd_m", "usd"),
            ("capex", "Capex", "capex_usd_m", "usd"), ("fcf", "분기 FCF", "fcf_usd_m", "usd"),
            ("cash", "현금", "cash_usd_m", "usd"), ("mkt", "유가증권", "marketable_securities_usd_m", "usd"),
            ("debt", "부채·리스", "debt_and_leases_usd_m", "usd")]
    OPS = [("subs", "소비자 가입자", "subscribers_m", "man"), ("arpu", "ARPU", "arpu_usd", "arpu"),
           ("gw", "명판 컴퓨트", "ai_nameplate_gw", "gw"), ("launch", "발사", "launches", "cnt"),
           ("conn", "Connectivity 매출", "rev_connectivity_usd_m", "usd"),
           ("si", "AI(SI) 매출", "rev_si_usd_m", "usd"), ("space", "Space 매출", "rev_space_usd_m", "usd")]
    rows = []
    for rid, label, key, kind in MACH:
        cells = []
        for c in cols:
            q = by_q.get(c) or {}
            v = q.get(key)
            src = (q.get("src") or {}).get(key) or {}
            h = hist.get(c) or {}
            if v is None and h.get(key) is not None and str(h.get("fin_source", "")).startswith("http"):
                # 기계가 못 만든 분기 — 탐사 엔진이 S-1 원문에서 기입하고 검증관이 대조한 값(관문 check_kpi_fin)
                v = h[key]
                cells.append({"v": v, "t": fmt_kind(v, kind, lang), "mk": "S-1",
                              "src": {"origin": "S-1 원문(탐사 기입)", "originId": "s1",
                                      "originL": L(lang, "pc.o.s1"), "url": h["fin_source"],
                                      "filed": h.get("published"),
                                      "how": (h.get("fin_note") or L(lang, "pc.how.s1_table"))
                                      + L(lang, "pc.how.s1_verify")}})
                continue
            how = src.get("how") or src.get("note")
            # FCF 는 언제나 계산값(영업현금흐름 − Capex) — 공시 원문에 분기 FCF 줄이 없다(외부 검수 G6)
            derived = bool(v is not None and (src.get("derived") or rid == "fcf" or str(how or "").startswith("누적")))
            cells.append({"v": v, "t": fmt_kind(v, kind, lang), "mk": L(lang, "pc.mk.calc") if derived else "",
                          "src": {"origin": "공시 자동", "originId": "auto", "originL": L(lang, "pc.o.auto_full"),
                                  "form": src.get("form"), "filed": src.get("filed"),
                                  "concept": src.get("concept"), "how": how, "url": None}})
        rows.append({"id": rid, "label": L(lang, "pc.row." + rid) if lang != "ko" else label,
                     "origin": "공시 자동", "originId": "auto", "cells": cells})
    for rid, label, key, kind in OPS:
        cells = []
        for c in cols:
            h = hist.get(c) or {}
            v = h.get(key)
            cells.append({"v": v, "t": fmt_kind(v, kind, lang),
                          "src": {"origin": "탐사 취재", "originId": "probe", "originL": L(lang, "pc.o.probe_full"),
                                  "url": h.get("source"), "filed": h.get("published"),
                                  "how": L(lang, "pc.how.probe") if v is not None else
                                  (L(lang, "pc.how.noq") if h else L(lang, "pc.how.norec"))}})
        rows.append({"id": rid, "label": L(lang, "pc.row." + rid) if lang != "ko" else label,
                     "origin": "탐사 취재", "originId": "probe", "cells": cells})
    # 병합 규칙 — 공시 재무가 비면 S-1 기입값(출처 URL·검증관 대조 필수)만 채우고 칸마다 'S-1' 표식을 단다.
    # 누적 공시의 차분으로 만든 분기 값은 '계산' 표식. 둘 다 없으면 '—'.
    return {"cols": cols, "rows": rows}


def fmt_kind(v, kind, lang="ko"):
    import i18n
    if v is None:
        return "—"
    if kind == "usd":
        return usd_m_ko(v) if lang == "ko" else i18n.usd_m(lang, v)
    if kind == "man":
        return man_ko(v) if lang == "ko" else i18n.count_m(lang, v)
    if kind == "arpu":
        return f"${v:,.0f}"
    if kind == "gw":
        return i18n._dec(lang, f"{v:g}") + "GW"
    if kind == "cnt":
        return L(lang, "pc.unit.launches", n=int(v), v=f"{v:,.0f}")
    return str(v)


TILES = [("revenue", "매출"), ("subs", "소비자 가입자"), ("arpu", "ARPU"), ("si", "AI(SI) 매출"),
         ("gw", "명판 컴퓨트"), ("fcf", "분기 FCF")]


def qshift(label, n):
    """분기 라벨 이동 — '3Q26' 에서 n 분기 앞(음수=과거). 형식이 다르면 None."""
    m = re.match(r"([1-4])Q(\d{2})$", label or "")
    if not m:
        return None
    k = int(m.group(2)) * 4 + int(m.group(1)) - 1 + n
    return f"{k % 4 + 1}Q{k // 4:02d}"


def kpi_tiles(fin):
    """KPI 타일 — 화살표는 **바로 앞 분기(QoQ)** 와만 비교한다. 그 분기가 비어 있으면 화살표를 그리지 않는다.
    (2026-10-27 외부 검수 G6: '값이 있는 직전 점'과 비교하던 코드가 ARPU 는 QoQ, FCF 는 YoY 로 기준을 조용히 바꿨다)
    전년 동기(YoY)는 양수끼리일 때만 % 로 따로 싣는다(음수 기준의 % 는 뜻이 뒤집힌다)."""
    rows = {r["id"]: r for r in fin["rows"]}
    cols = fin["cols"]
    out = []
    for rid, label in TILES:
        r = rows.get(rid)
        if not r:
            continue
        pts = [(i, c["v"]) for i, c in enumerate(r["cells"]) if isinstance(c["v"], (int, float))]
        last = pts[-1] if pts else None
        by = {cols[i]: c["v"] for i, c in enumerate(r["cells"])}
        dirn, yoy = "none", None
        if last:
            pv = by.get(qshift(cols[last[0]], -1))
            if isinstance(pv, (int, float)):
                d = last[1] - pv
                dirn = "up" if d > 0 else ("down" if d < 0 else "flat")
            yv = by.get(qshift(cols[last[0]], -4))
            if isinstance(yv, (int, float)) and yv > 0 and last[1] > 0:
                yoy = last[1] / yv - 1
        out.append({"id": rid, "label": r["label"], "value": r["cells"][last[0]]["t"] if last else "—",
                    "q": cols[last[0]] if last else "", "dir": dirn, "yoy": yoy,
                    "mk": (r["cells"][last[0]].get("mk") or "") if last else "", "origin": r["origin"],
                    "originId": r.get("originId", ""),
                    "series": [c["v"] if isinstance(c["v"], (int, float)) else None for c in r["cells"]]})
    return out


def engine_outcome(eng, run_date):
    """엔진 마지막 실행 결론 → success · failure · cancelled · timed_out · superseded · none (화면·관제탑 공용).

    실패한 실행이라도 그 실행일(KST)의 관측이 판단층에 게시돼 있으면 'superseded'(보류 후 게시 — 관문에 보류된
    산출물이 수리 뒤 게시됐다), 그보다 뒤 날짜의 관측이 있으면 'success'(그 뒤 회차가 새 관측을 냈다). 판단층이 낡지 않았는데 '엔진 실패'를
    다음 회차까지 계속 띄우면 멈춘 사이트처럼 보이고 관제탑은 7일마다 헛경보를 낸다(2026-11-03: 11/01 월간이
    무관한 selftest 고장으로 보류 → 11/03 게시 뒤에도 '엔진 실패'). 판정은 날짜 대조 한 가지뿐이다.
    """
    eng = eng or {}
    c = eng.get("conclusion")
    if c not in RUN_KO:
        return "none"
    if c != "success" and run_date:
        try:
            d = datetime.fromisoformat(str(eng.get("created_at")).replace("Z", "+00:00")).astimezone(KST).date()
        except Exception:
            d = None
        if d is not None and str(run_date)[:10] >= d.isoformat():
            # 같은 날 = 그 실행의 산출물이 늦게 게시됐다(보류 후 게시) · 더 뒤 날짜 = 그 뒤 회차가 새 관측을 냈다(정상)
            return "superseded" if str(run_date)[:10] == d.isoformat() else "success"
    return c


def run_info(st, watch, vres, today, lang="ko", audit=None):
    run = st.get("run") or {}
    eng = ((watch or {}).get("engine") or {}).get("last_run") or {}
    outcome = engine_outcome(eng, run.get("run_date"))
    try:
        from build_site import probe_schedule
        sch = probe_schedule(run.get("run_date"), st.get("triggers_next_12m"), today)
    except Exception:
        sch = {"next": "", "overdue_days": 0, "age_days": None, "stale": False, "trigger": None}
    checked = int((vres or {}).get("checked") or 0)
    ok = int((vres or {}).get("match") or 0) + int((vres or {}).get("rounding") or 0)
    return {"id": run.get("run_id", ""), "date": run.get("run_date", ""), "mode": run.get("mode", ""),
            "number": run.get("run_number"), "prev": run.get("previous_run_id"),
            "summary": [s for s in run.get("summary") or [] if isinstance(s, str)],
            "engine": L(lang, "pc.run." + outcome),
            "engineOk": outcome in ("success", "superseded"), "engineDate": (eng.get("created_at") or "")[:10],
            "verify": [ok, checked], "next": sch.get("next", ""), "overdue": sch.get("overdue_days", 0),
            "stale": sch.get("stale", False), "age": sch.get("age_days"),
            "audit": audit_info(audit, today)}


def audit_info(audit, today):
    """2중 검증(숫자 감사관 probe_audit) 결과 — 3일 안의 감사만 화면에 싣는다(낡은 '통과'를 보이지 않게)."""
    a = audit or {}
    try:
        d = datetime.fromisoformat(a.get("checked_at", "")).date()
    except Exception:
        return None
    if (today - d).days > 3 or not a.get("n"):
        return None
    return {"ok": int(a.get("ok") or 0), "n": int(a.get("n") or 0), "bad": len(a.get("mismatch") or []),
            "date": d.isoformat()}


def _plain(md):
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md or "")
    return re.sub(r"[*_`>#]+", "", s).strip()


def changelog_summary(ar, run_id, n=3, width=110):
    """변화 이력의 그 회차 절 → 앞 문단 n 개(굵은 머리말 포함, width 자로 자름). 요약이 기록 안 된 회차용."""
    body, _ = ar.sanitize(ar.read_changelog())
    for title, md in split_sections(body):
        if title.split(" ")[0] != run_id:
            continue
        paras = [_plain(p) for p in re.split(r"\n\s*\n", md) if _plain(p)]
        return [p if len(p) <= width else p[:width - 1].rstrip() + "…" for p in paras[:n]]
    return []


def delta_blocks(st, ar, n=3, lang="ko"):
    """② 이번 회차에 바뀐 것 — 최신이 사건 회차면 [사건 회차] + [직전 월간 회차] 두 블록, 월간이면 하나.

    요약은 기록된 것만 쓴다: 현재 회차는 state.run.summary, 지난 회차는 run_history 줄의 summary,
    그것도 없으면 변화 이력(changelog)의 그 회차 절 앞 문단. 새로 지어내지 않는다.
    """
    run = st.get("run") or {}
    hist = {h.get("run_id"): h for h in st.get("run_history") or [] if isinstance(h, dict)}

    def summ(rid, own=None):
        s = [x for x in (own or (hist.get(rid) or {}).get("summary") or []) if isinstance(x, str)]
        return (s or changelog_summary(ar, rid, n))[:n]
    blocks = [{"id": run.get("run_id", ""),
               "kind": L(lang, "pc.delta.event") if run.get("mode") == "event" else L(lang, "pc.delta.monthly"),
               "lines": summ(run.get("run_id"), run.get("summary"))}]
    if run.get("mode") == "event":
        prev = run.get("previous_monthly_run_id") or ""
        if not prev:      # 기록이 없으면 run_history 에서 사건 회차가 아닌 마지막 줄
            months = [h.get("run_id") for h in st.get("run_history") or []
                      if isinstance(h, dict) and re.fullmatch(r"\d{4}-\d{2}", str(h.get("run_id")))]
            prev = months[-1] if months else ""
        if prev:
            blocks.append({"id": prev, "kind": L(lang, "pc.delta.prev_monthly"), "lines": summ(prev)})
    return blocks


def trigger_rows(st, today, lang="ko"):
    try:
        from spacex_watch import parse_trigger_date
        from build_site import _window_end
    except Exception:
        parse_trigger_date = _window_end = None
    out = []
    for t in st.get("triggers_next_12m") or []:
        if not isinstance(t, dict):
            continue
        d = parse_trigger_date(t.get("expected_date")) if parse_trigger_date else None
        we = _window_end(t.get("expected_date", "")) if _window_end else None
        if d is None:
            when, dday = L(lang, "pc.when.tbd"), None
        else:
            dday = (d - today).days
            if dday < 0 and we is not None and today <= we:
                import i18n
                when = L(lang, "pc.when.window", end=i18n.md(lang, we.isoformat()))
            elif dday < 0:
                when = L(lang, "pc.when.passed", n=-dday)
            else:
                when = "D-day" if dday == 0 else f"D-{dday}"
        st_raw = t.get("status", "대기")
        st_id = TRIGGER_STATUS_ID.get(st_raw)
        out.append({"id": t.get("id", ""), "name": t.get("name", ""), "expected": t.get("expected_date", ""),
                    "status": st_raw, "statusL": L(lang, "pc.tst." + st_id) if st_id else "",
                    # 엔진이 자유 문장으로 적은 상태('부분 확인(…)')는 콘텐츠 — 번역 칸(i18n_content COCKPIT probe_trig)
                    "statusText": "" if st_id else st_raw,
                    "when": when, "dday": dday,
                    "sort": d.isoformat() if d else "9999", "check": t.get("check", ""),
                    "note": t.get("note", ""), "prev": t.get("prev", "")})
    out.sort(key=lambda r: (r["status"] != "대기", r["sort"]))
    return out


def event_rows(watch, essays_doc, today, triggers, lang="ko"):
    out = []
    cut = (today - timedelta(days=90)).isoformat()
    try:
        from spacex_watch import trigger_kind, event_title
    except Exception:
        def trigger_kind(_):
            return None

        def event_title(e, _lang):
            return e.get("title", "")
    for e in (watch or {}).get("events") or []:
        if not isinstance(e, dict) or (e.get("date") or "") < cut:
            continue
        kind = e.get("kind") or "filing"
        rel_t = [t["id"] for t in triggers if trigger_kind(t["name"]) == kind]
        rel_ax = {"starship": ["B"], "launch_fail": ["B"], "earnings": ["A", "C", "D"],
                  "financing": ["D"], "contract": ["C", "D"], "competitor": ["A", "E"]}.get(kind, [])
        # 제목·양식 칸은 상태에서 그 언어로(기계가 만든 문장은 콘텐츠가 아니다) — 공시 양식 코드(8-K)는 그대로
        src = e.get("source", "")
        form = e.get("form", "")
        if src == "Launch Library 2":
            form = L(lang, "pc.kind.competitor" if kind == "competitor" else "pc.kind.launch")
        elif src == "SpaceX IR":
            form = L(lang, "pc.kind.ir")
        out.append({"id": "ev-" + re.sub(r"[^0-9A-Za-z]", "", (e.get("accn") or e.get("id") or e.get("url") or ""))[-16:],
                    "date": e.get("date", ""), "kind": kind,
                    "kindKo": L(lang, "pc.kind." + (kind if kind in EVENT_KIND_KO else "filing")),
                    "title": event_title(e, lang), "url": e.get("url", ""), "source": src,
                    "form": form, "axes": rel_ax, "triggers": rel_t})
    for e in (essays_doc or {}).get("essays") or []:
        if not isinstance(e, dict) or e.get("company") != "spacex" or (e.get("date") or "") < cut:
            continue
        wd = e.get("status") == "withdrawn"
        # 철회 에세이는 원제목·사유를 싣지 않는다 — 사유에는 틀린 숫자가 인용돼 있고, 제목이
        # 페이지에 다시 나타나면 철회가 무효가 된다(관문 verify_pages 가 막는다). 정정 문구만.
        out.append({"id": "es-" + e.get("slug", "")[-10:], "date": e.get("date", ""),
                    "kind": "withdraw" if wd else "essay",
                    "kindKo": L(lang, "pc.kind.withdraw") if wd else L(lang, "pc.kind.essay"),
                    "title": L(lang, "pc.withdrawn_title") if wd else e.get("title", ""),
                    "url": "journal.html#companion",
                    "source": L(lang, "pc.essay_source"), "form": L(lang, "pc.essay_form"), "note": "",
                    "axes": [], "triggers": []})
    out.sort(key=lambda r: r["date"], reverse=True)
    return out


def cockpit_rows(st, ar, today, lang="ko"):
    """마일스톤 · 트리거 · 변화 요약 행 — 화면(build)과 번역 엔진(cockpit_nodes)이 같은 함수로 만든다."""
    axes = st.get("axes") or {}
    files = ar.report_files()
    meanings = meanings_from_reports(sorted(files, key=lambda f: f.stem), [k[:1].upper() for k in axes.keys()])
    return (milestone_rows(st, ar, meanings, today, lang), trigger_rows(st, today, lang),
            delta_blocks(st, ar, lang=lang))


def localize_rows(lang, ms, triggers, delta, cache_dir=None):
    """다른 언어 화면 — 번역 캐시(관문 통과 · 원문 해시 일치)가 있는 행만 그 언어 문장으로. 없으면 원문(표식)."""
    if lang == "ko":
        return ms, triggers, delta
    import i18n_content as IC
    sp = IC.COCKPIT

    def ap(kind, rows):
        return [IC.apply_node(kind, lang, r.get("id"), r, sp[kind], cache_dir) if r.get("id") else r for r in rows]
    return ap("probe_ms", ms), ap("probe_trig", triggers), ap("probe_delta", delta)


def cockpit_nodes(ar, today=None):
    """번역 엔진용 → {kind: [(id, 날짜, 행)]}. 날짜 '' = 늘 걸려 있는 화면(엔진이 오늘로 친다)."""
    st = ar.read_state() or {}
    if not st:
        return {}
    ms, trig, delta = cockpit_rows(st, ar, today or kst_today(), "ko")
    return {"probe_ms": [(r["id"], "", r) for r in ms if r.get("id")],
            "probe_trig": [(r["id"], "", r) for r in trig if r.get("id")],
            "probe_delta": [(b["id"], "", b) for b in delta if b.get("id")]}


def scenario_rows(st, lang="ko"):
    sc = st.get("scenarios") or {}
    out = []
    for k in ("bull", "base", "bear"):
        ko = L(lang, "pc.scen." + k)
        s = sc.get(k) or {}
        y = s.get("y2036") or {}
        out.append({"key": k, "ko": ko, "prob": s.get("probability"), "prev": s.get("probability_prev"),
                    "vps": s.get("value_per_share_usd"), "multiple": s.get("terminal_multiple"),
                    "rationale": s.get("rationale", ""),
                    "rev": y.get("revenue_usd_bn"), "op": y.get("op_income_usd_bn"),
                    "fcf": y.get("fcf_usd_bn"), "netDebt": y.get("net_debt_usd_bn")})
    return out


def rule_rows(st, lang="ko"):
    out = []
    for r in st.get("probability_adjustment_rules") or []:
        if not isinstance(r, dict):
            continue
        d = []
        for k in ("bull", "base", "bear"):
            ko = L(lang, "pc.scen." + k)
            if isinstance(r.get(k), (int, float)):
                d.append(f"{ko} {'+' if r[k] > 0 else '−'}{abs(r[k]) * 100:.0f}p")
        st_txt = str(r.get("status", "대기"))
        state = "발동" if st_txt.startswith("발동") else "대기"
        out.append({"id": r.get("id", ""), "cond": r.get("condition", ""), "delta": " · ".join(d),
                    "state": state, "status": st_txt})
    props = [{"cond": p.get("condition", ""), "reason": p.get("reason", ""), "on": p.get("proposed_on", "")}
             for p in st.get("rule_proposals_not_applied") or [] if isinstance(p, dict)]
    return out, props


# ── 보고서 · 변화 이력 · 출처 ──────────────────────────────────────

def split_sections(md):
    """## 머리글 기준으로 절을 나눈다 → [(제목, 본문 md)]. 첫 # 제목 앞부분은 '개요'."""
    out, title, buf = [], "개요", []
    for ln in (md or "").splitlines():
        m = re.match(r"^##\s+(.+)$", ln.strip())
        if m:
            if "".join(buf).strip():
                out.append((title, "\n".join(buf)))
            title, buf = m.group(1).strip(), []
            continue
        if ln.startswith("# "):
            continue
        buf.append(ln)
    if "".join(buf).strip():
        out.append((title, "\n".join(buf)))
    return out


def toc_label(title):
    t = re.sub(r"\s*\(.*?\)\s*", " ", title).strip()
    t = re.sub(r"\s+[—-]\s+.*$", "", t) if t.upper().startswith("PHASE") else t
    m = re.match(r"^(\d+)\.\s*(.+)$", t)
    return (m.group(1) + " " + m.group(2)) if m else t


def report_nodes(ar, axes):
    """보고서 공개분의 절 → [(파일 stem, 절 번호, 보고 날짜, {"title", "md"})].

    화면(report_bundle)과 번역 엔진(translate_content)이 **같은 절**을 본다 — 두 벌이면
    번역한 절과 화면의 절이 갈라진다. '개요' 절 제목은 카탈로그(pc.rep.overview)가 맡는다(빈 제목).
    """
    from build_site import ko_axes
    out = []
    for f in ar.report_files():
        body, _ = ar.sanitize(f.read_text(encoding="utf-8"))
        m = re.search(r"(20\d{2})-(\d{2})(?:-(\d{2}))?", f.stem)
        d = f"{m.group(1)}-{m.group(2)}-{m.group(3) or '01'}" if m else ""
        for i, (title, md) in enumerate(split_sections(body)):
            out.append((f.stem, i, d,
                        {"title": "" if title == "개요" else ko_axes(title, axes), "md": ko_axes(md, axes)}))
    return out


def report_bundle(ar, axes, lang="ko"):
    """보고서별 절 HTML(준법 필터 통과본) — PROBE_DATA 와 별도 덩어리.
    다른 언어는 번역 캐시(관문 통과·원문 해시 일치)가 있는 절만 그 언어로, 나머지는 원문(표식)."""
    from build_site import report_title
    import i18n_content as IC
    nodes = {}
    for stem, i, _, node in report_nodes(ar, axes):
        nodes.setdefault(stem, []).append((i, IC.apply_node("probe", lang, f"{stem}-s{i}", node, IC.PROBE)))
    reps = []
    for f in ar.report_files():
        _, info = ar.sanitize(f.read_text(encoding="utf-8"))
        secs = []
        for i, node in nodes.get(f.stem, []):
            title = node["title"] or L(lang, "pc.rep.overview")
            secs.append({"id": f"s{i}", "title": title, "toc": toc_label(title),
                         "html": ar.md_to_html(node["md"])})
        reps.append({"id": f.stem, "title": report_title(f), "phase4Cut": info["phase4"],
                     "blocksCut": info["blocks"], "sections": secs})
    return reps


def changelog_runs(ar, axes):
    from build_site import ko_axes
    body, _ = ar.sanitize(ar.read_changelog())
    runs = []
    for title, md in split_sections(body):
        if title == "개요":
            continue
        rid = title.split(" ")[0]
        runs.append({"id": rid, "title": ko_axes(title, axes), "html": ar.md_to_html(ko_axes(md, axes))})
    runs.sort(key=lambda r: r["id"], reverse=True)
    return runs


_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^\s)]+)\)")
_DATE_IN = re.compile(r"(20\d{2})[-.](\d{1,2})(?:[-.](\d{1,2}))?")


def source_rows(reports_md, st, events, lang="ko"):
    """URL 전수 중복 제거 — 도메인·문서명·날짜·그 출처를 쓴 주장 수·주장 목록."""
    srcs = {}

    def add(url, name, where, claim):
        url = url.rstrip(".,")
        s = srcs.setdefault(url, {"url": url, "domain": urlparse(url).netloc.replace("www.", ""),
                                  "name": name or "", "date": "", "claims": []})
        if name and not s["name"]:
            s["name"] = name
        if not s["date"]:
            m = _DATE_IN.search(name or "") or _DATE_IN.search(claim or "")
            if m:
                s["date"] = f"{m.group(1)}-{int(m.group(2)):02d}" + (f"-{int(m.group(3)):02d}" if m.group(3) else "")
        if len(s["claims"]) < 40:
            s["claims"].append({"where": where, "text": re.sub(r"\s+", " ", _LINK.sub(r"\1", claim or ""))[:160]})
    for rid, md in reports_md:
        sec = L(lang, "pc.rep.overview")
        for ln in md.splitlines():
            m = re.match(r"^##\s+(.+)$", ln.strip())
            if m:
                sec = toc_label(m.group(1))
                continue
            for name, url in _LINK.findall(ln):
                add(url, name, L(lang, "pc.where.report", r=rid, s=sec), ln.strip().lstrip("|-> "))
    for m in st.get("milestones") or []:
        pg = m.get("progress") if isinstance(m.get("progress"), dict) else {}
        u = pg.get("source", "")
        if isinstance(u, str) and u.startswith("http"):
            add(u, "", L(lang, "pc.where.milestone", id=m.get("id")), m.get("statement", ""))
    for h in st.get("kpi_history") or []:
        if isinstance(h, dict) and str(h.get("source", "")).startswith("http"):
            add(h["source"], "", L(lang, "pc.where.kpi", q=h.get("quarter")), L(lang, "pc.where.kpi_claim", q=h.get("quarter")))
    for e in events:
        if str(e.get("url", "")).startswith("http"):
            add(e["url"], e.get("title", ""), L(lang, "pc.where.event", d=e.get("date")), e.get("title", ""))
    rows = sorted(srcs.values(), key=lambda s: (-len(s["claims"]), s["domain"]))
    for i, s in enumerate(rows):
        s["id"] = f"src{i}"
        s["n"] = len(s["claims"])
    return rows


def search_index(ms, events, reports, changelog, sources, triggers, lang="ko"):
    """검색 색인 [{kind, id, title, text(앞 300자), anchor}] — 빌드 시점에 만든다."""
    def plain(h):
        return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", h or "")).strip()
    idx = []
    for m in ms:
        st_l = m["status"] if lang == "ko" else L(lang, "pc.st." + m["cls"])
        idx.append({"kind": L(lang, "pc.ks.milestone"), "id": m["id"], "title": f"{m['id']} {m['text']}",
                    "text": f"{m['axisKo']} · {st_l} · {m.get('cur') or ''} → {m.get('tgt') or ''}"[:300],
                    "anchor": f"milestones/{m['id']}"})
    for e in events:
        idx.append({"kind": L(lang, "pc.ks.event"), "id": e["id"], "title": e["title"],
                    "text": f"{e['date']} · {e['kindKo']} · {e['source']} {e.get('note', '')}"[:300],
                    "anchor": f"events/{e['id']}"})
    for t in triggers:
        idx.append({"kind": L(lang, "pc.ks.trigger"), "id": t["id"], "title": f"{t['id']} {t['name']}",
                    "text": f"{t['expected']} {t['check']} {t['note']}"[:300], "anchor": f"triggers/{t['id']}"})
    for r in reports:
        for s in r["sections"]:
            idx.append({"kind": L(lang, "pc.ks.report"), "id": f"{r['id']}:{s['id']}", "title": f"{r['id']} · {s['toc']}",
                        "text": plain(s["html"])[:300], "anchor": f"report/{r['id']}:{s['id']}",
                        "full": plain(s["html"])[:4000]})
    for c in changelog:
        idx.append({"kind": L(lang, "pc.ks.changelog"), "id": c["id"], "title": c["title"], "text": plain(c["html"])[:300],
                    "anchor": f"changelog/{c['id']}", "full": plain(c["html"])[:2000]})
    for s in sources:
        idx.append({"kind": L(lang, "pc.ks.source"), "id": s["id"], "title": f"{s['domain']} {s['name']}"[:160],
                    "text": (f"{s['url']} · " + L(lang, "pc.d.claims_n", n=s["n"]))[:300], "anchor": f"sources/{s['id']}"})
    return idx


def build(ar, today=None, watch=None, status=None, vres=None, kpi=None, essays=None, lang="ko"):
    """→ (PROBE_DATA, probe_reports). 판단층은 읽기만 한다."""
    st = ar.read_state() or {}
    today = today or kst_today()
    watch = read_json(DATA_DIR / "spacex_watch.json", {}) if watch is None else watch
    status = read_json(DATA_DIR / "fetch_status.json", {}) if status is None else status
    vres = read_json(AR_DIR / "state" / "verify_result.json", {}) if vres is None else vres
    kpi = read_json(DATA_DIR / "spacex_kpi.json", {}) if kpi is None else kpi
    essays = read_json(DATA_DIR / "essays.json", {}) if essays is None else essays
    axes = st.get("axes") or {}
    files = ar.report_files()
    ms, triggers, delta = cockpit_rows(st, ar, today, lang)
    events = event_rows(watch, essays, today, triggers, lang)     # 트리거 분류는 원문 이름으로(번역 전)
    ms, triggers, delta = localize_rows(lang, ms, triggers, delta)
    fin = kpi_series(kpi, st, lang)
    reports = report_bundle(ar, axes, lang)
    changelog = changelog_runs(ar, axes)
    reports_md = [(f.stem, ar.sanitize(f.read_text(encoding="utf-8"))[0]) for f in files]
    sources = source_rows(reports_md, st, events, lang)
    rules, props = rule_rows(st, lang)
    val = st.get("valuation") or {}
    mkt = st.get("market") or {}
    srcs_state = [{"name": r.get("source", "").split(":", 1)[-1],
                   "state": L(lang, "pc.src_state." + r.get("outcome")) if r.get("outcome") in SRC_STATE_KO
                   else L(lang, "pc.src_state.none")}
                  for r in ((status or {}).get("sources") or {}).values()
                  if isinstance(r, dict) and r.get("kind") == "companion"
                  and str(r.get("source", "")).startswith("spacex:")]
    data = {
        "v": 2, "today": today.isoformat(), "lang": lang,
        "run": run_info(st, watch, vres, today, lang, read_json(DATA_DIR / "spacex_audit.json", {})),
        "delta": delta,
        "price": {"v": mkt.get("price_usd"), "date": mkt.get("price_asof", ""), "src": mkt.get("price_source", "")},
        "band": {"lo": (val.get("fair_value_band_usd") or [None, None])[0],
                 "hi": (val.get("fair_value_band_usd") or [None, None])[-1],
                 "mid": val.get("fair_value_midpoint_usd"), "pw": val.get("probability_weighted_value_usd"),
                 "rate": val.get("discount_rate"), "rateBasis": val.get("discount_rate_basis", ""),
                 "multiple": val.get("multiple_crosscheck_basis", "")},
        "scen": scenario_rows(st, lang), "rules": rules, "proposals": props,
        "history": [h for h in st.get("run_history") or [] if isinstance(h, dict)],
        "axes": axis_rows(st, ms, lang), "milestones": ms, "triggers": triggers, "events": events,
        "fin": fin, "tiles": kpi_tiles(fin), "changelog": changelog, "sources": sources,
        "feeds": srcs_state, "panels": [{"id": p, "ko": L(lang, "pc.panel." + p)} for p, _ in PANELS],
    }
    data["search"] = search_index(ms, events, reports, changelog, sources, triggers, lang)
    fit_budget(data, [r["id"] for r in reports])
    return data, reports


PAYLOAD_BUDGET = 380 * 1024     # 관제실 데이터 덩어리 예산(selftest 상한 400KB 아래 여유)
KEEP_FULL_REPORTS = 2           # 본문 전체 검색을 늘 남기는 최신 보고서 수
SEARCH_FLOOR = 3                # 보장 단계에서도 검색 종류(출처·사건·이정표·트리거·변화 이력)마다 남기는 최소 건수


def _size(data):
    return len(json.dumps(data, ensure_ascii=False).encode("utf-8"))


def fit_budget(data, report_ids, budget=None):
    """예산을 넘으면 오래된 것부터 덜어낸다(2026-10-27: 같은 날 사건 회차 둘째 보고서가 407KB 로 상한을 넘겨
    selftest 가 실패 → 엔진 산출물이 main 에 게시되지 못했다. 보고서는 사건마다 늘어나므로 고정 상한만으로는
    언젠가 반드시 막힌다 — 덜어낼 순서를 정해 둔다).
    ① 오래된 보고서의 검색 본문(full)  ② 출처별 주장 목록(12 → 6건, 개수 n 은 그대로)  ③ 변화 이력 검색 본문.
    보고서·출처·제목·앞 300자 요약은 지우지 않는다(검색과 화면 링크는 그대로 산다)."""
    budget = PAYLOAD_BUDGET if budget is None else budget
    trimmed = []
    if _size(data) <= budget:
        return trimmed
    monthly = sorted(r for r in report_ids if re.fullmatch(r"\d{4}-\d{2}", r))
    events = sorted(r for r in report_ids if r not in monthly)
    keep = set(events[-KEEP_FULL_REPORTS:]) | set(monthly[-1:])      # 최신 사건 2 + 최신 월간 1 은 늘 본문 검색
    order = [r for r in events if r not in keep] + [r for r in monthly if r not in keep]   # 옛 사건부터, 월간은 나중
    for rid in order:
        hit = False
        for e in data.get("search") or []:
            if e.get("anchor", "").startswith(f"report/{rid}:") and "full" in e:
                e.pop("full")
                hit = True
        if hit:
            trimmed.append("full:" + rid)
            if _size(data) <= budget:
                break
    for cap in (12, 6):
        if _size(data) <= budget:
            break
        for src in data.get("sources") or []:
            if len(src.get("claims") or []) > cap:
                src["claims"] = src["claims"][:cap]
        trimmed.append(f"claims:{cap}")
    # 2026-11-03: 11월 월간 보고서가 들어오자 ①~③을 다 덜어도 434KB — 보고서·출처가 쌓일수록 '덜어낼 것'도
    # 끝까지 정해 둬야 한다. 아래는 옛 보고서(최신 사건 2 + 최신 월간 1 밖)부터, 화면 링크는 남기고 검색 군살만 뺀다.
    old = set(order)

    def _is_old_rep(e):
        a_ = e.get("anchor", "")
        return a_.startswith("report/") and a_[7:].split(":")[0] in old

    def s_changelog():
        for e in data.get("search") or []:
            if e.get("anchor", "").startswith("changelog/"):
                e.pop("full", None)

    def s_claims3():
        for src in data.get("sources") or []:
            src["claims"] = [dict(c, text=(c.get("text") or "")[:90]) for c in (src.get("claims") or [])[:3]]

    def s_old_text():
        for e in data.get("search") or []:
            if _is_old_rep(e):
                e["text"] = (e.get("text") or "")[:80]

    def s_old_sections():
        seen, out = set(), []
        for e in data.get("search") or []:
            if _is_old_rep(e):
                rid = e["anchor"][7:].split(":")[0]
                if rid in seen:
                    continue                 # 옛 보고서는 첫 절 하나만 검색 입구로 남긴다
                seen.add(rid)
            out.append(e)
        data["search"] = out

    def _old_claim(c):
        w = c.get("where") or ""
        return any(k in w for k in old) and not any(k in w for k in keep)

    def s_old_claims():
        for src in data.get("sources") or []:
            # 옛 보고서만 인용한 주장은 뺀다 — 이정표·KPI·사건·최신 보고서가 인용한 주장은 남는다(개수 n 은 그대로)
            src["claims"] = [c for c in src.get("claims") or [] if not _old_claim(c)]

    def s_old_sources():
        gone = {src.get("id") for src in data.get("sources") or [] if not src.get("claims")}
        data["search"] = [e for e in data.get("search") or []
                          if not (e.get("anchor", "").startswith("sources/") and e["anchor"][8:] in gone)]

    def s_old_search():
        data["search"] = [e for e in data.get("search") or [] if not _is_old_rep(e)]

    def s_old_rows():
        data["sources"] = [src for src in data.get("sources") or [] if src.get("claims")]

    # 마지막 두 단계까지 가면 옛 보고서는 검색에서 빠지고 보고서 목록·본문으로만 읽힌다(화면에서 사라지지는 않는다)
    for name, step in (("full:changelog", s_changelog), ("claims:3", s_claims3), ("text:old", s_old_text),
                       ("sections:old", s_old_sections), ("claims:old", s_old_claims),
                       ("sources:old", s_old_sources), ("search:old", s_old_search), ("rows:old", s_old_rows)):
        if _size(data) <= budget:
            break
        step()
        trimmed.append(name)
    # 2026-11-09: 위 단계를 다 밟아도 420KB — 11/06·11/07·11/08 사건 보고서 3편이 이 예산에 막혀 게시되지 못했다
    # ('바닥 308KB 고정'은 옛 보고서 수에 대해서만 참이었다 — 최신 보고서·출처 자체가 커지면 바닥도 오른다).
    # 이제 마지막 단계가 **예산을 보장**한다: 남은 검색 입구를 우선순위가 낮은 것부터 덜어 낸다. 화면의 보고서
    # 목록·본문·이정표·트리거는 그대로 — 덜어지는 것은 검색 색인과 출처 주장 미리보기뿐이다.
    newest_ev = events[-1:] if events else []

    def s_keep_one():                       # 최신 사건 1 + 최신 월간 1 만 본문 검색
        for e in data.get("search") or []:
            a_ = e.get("anchor", "")
            if a_.startswith("report/") and "full" in e and a_[7:].split(":")[0] not in set(newest_ev) | set(monthly[-1:]):
                e.pop("full")

    def s_claims1():
        for src in data.get("sources") or []:
            src["claims"] = [dict(c, text=(c.get("text") or "")[:90]) for c in (src.get("claims") or [])[:1]]

    def s_full_cap():
        for e in data.get("search") or []:
            if isinstance(e.get("full"), str) and len(e["full"]) > 3000:
                e["full"] = e["full"][:3000]

    for name, step in (("full:keep1", s_keep_one), ("claims:1", s_claims1), ("full:cap3000", s_full_cap)):
        if _size(data) <= budget:
            break
        step()
        trimmed.append(name)
    # 보장 단계 — 검색 입구를 낮은 우선순위부터 하나씩(출처 → 사건 → 이정표 → 트리거 → 변화 이력 → 보고서 뒤쪽 절)
    # 2026-11-14: 11/14 사건 회차가 58KB 초과 → 이 단계가 출처·사건·이정표 검색 입구를 **통째로** 지웠고(250건),
    # '검색 색인은 모든 종류를 덮는다'는 저장소 selftest 가 실패해 관문을 통과한 보고서가 main 에 못 들어갔다.
    # 종류 하나를 통째로 비우는 것과 몇 건 남기는 것의 차이는 1KB 안팎이다 — 먼저 종류마다 SEARCH_FLOOR 건을
    # 남기며 덜고(낮은 우선순위부터), 그래도 넘을 때만 바닥 없이 다시 던다(예산 보장은 그대로).
    # 2026-12-22: 12/22 사건 회차에서 바닥 3 바퀴로도 모자라자 바닥 없는 바퀴가 **우선순위 맨 앞의 출처를 통째로**
    # 지웠다(검색 305건 삭제, 출처 행 188 은 화면에 그대로) → 같은 selftest 가 다시 실패해 데일리가 섰다.
    # 바닥 없는 바퀴로 가기 전에 ① 바닥 1 바퀴 ② 검색 본문(full) 전부 덜기 ③ 검색 입구가 가리키지 않는
    # 옛 출처 행 덜기 를 먼저 밟는다 — 종류를 비우는 것은 정말 예산이 그것밖에 없을 때뿐이다.
    prio = ("sources/", "events/", "milestones/", "triggers/", "changelog/", "report/")
    dropped = 0

    def _search_pass(floor):
        nonlocal dropped
        srch = data.get("search") or []
        for pref in prio:
            idx = [i for i, e in enumerate(srch) if e.get("anchor", "").startswith(pref)]
            if pref == "report/":           # 보고서는 절마다 첫 절을 남기고 뒤쪽 절부터
                firsts, rest = set(), []
                for i in idx:
                    rid = srch[i]["anchor"][7:].split(":")[0]
                    (rest.append(i) if rid in firsts else firsts.add(rid))
                idx = rest
            else:
                idx = idx[floor:]           # 종류마다 앞쪽 floor 건은 남긴다(바닥 없는 마지막 바퀴는 0)
            for i in reversed(idx):
                srch[i] = None
                dropped += 1
                if dropped % 10 == 0:
                    data["search"] = [e for e in srch if e is not None]
                    if _size(data) <= budget:
                        break
            data["search"] = [e for e in srch if e is not None]
            srch = data["search"]
            if _size(data) <= budget:
                return

    def _drop_source_rows(protect):
        rows = sorted(data.get("sources") or [], key=lambda x: str(x.get("date") or ""))
        keep_ids = ({e["anchor"][8:] for e in data.get("search") or [] if e.get("anchor", "").startswith("sources/")}
                    if protect else set())
        n0 = len(rows)
        while _size(data) > budget:
            cand = [x for x in rows if x.get("id") not in keep_ids]
            if not cand:
                break
            gone = {id(x) for x in cand[:max(1, len(cand) // 10)]}
            rows = [x for x in rows if id(x) not in gone]
            data["sources"] = rows
        return n0 - len(rows)

    if _size(data) > budget:
        for floor in (SEARCH_FLOOR, 1):
            _search_pass(floor)
            if _size(data) <= budget:
                break
        trimmed.append(f"search:drop{dropped}")
    if _size(data) > budget:                # 검색 본문 전부 덜기(제목·앞 요약은 남아 검색 입구는 산다)
        for e in data.get("search") or []:
            e.pop("full", None)
        trimmed.append("full:all")
    if _size(data) > budget:                # 검색 입구가 가리키지 않는 옛 출처 행부터
        trimmed.append(f"sources:old{_drop_source_rows(True)}")
    if _size(data) > budget:                # 그래도 넘을 때만 바닥 없이 — 예산 보장
        d0 = dropped
        _search_pass(0)
        trimmed.append(f"search:nofloor{dropped - d0}")
    if _size(data) > budget:                # 그래도 넘으면 출처 행을 오래된 날짜부터(최근 출처는 남긴다)
        trimmed.append(f"sources:drop{_drop_source_rows(False)}")
    over = _size(data) > budget
    data["budget"] = {"bytes": _size(data), "limit": budget, "trimmed": trimmed, "over": over}
    return trimmed


# ────────────────────────────────────────────────────────────────
# 관제판(첫 화면) 정적 HTML
# ────────────────────────────────────────────────────────────────

DISCLAIMER = "기계 생성 가정 · 투자 권유 아님 · 목표가 아님"
SCEN_GAP = 110       # 게이지 눈금 글자를 한 줄로 묶는 간격(viewBox 단위 — 모바일 글자 14 기준 라벨 폭 ≈ 80~100)


def label_w(s, em=14):
    """게이지 글자 폭 어림(viewBox 단위) — 가장 큰 글자(모바일 14) 기준. 한글 1em, 그 밖 0.6em."""
    return sum(em if ord(c) > 0x3000 else em * 0.6 for c in s)


def gauge_svg(d, lang="ko"):
    """① 가격 vs 가정 가치 밴드 — 인라인 SVG. '목표가'·'상승여력' 표현 없음."""
    p, b = d["price"].get("v"), d["band"]
    vals = [x for x in (p, b.get("hi"), b.get("lo")) + tuple(s.get("vps") for s in d["scen"])
            if isinstance(x, (int, float))]
    top = max(vals + [100]) * 1.15
    top = int((top + 49) // 50 * 50)
    W, X0, X1 = 520, 14, 506

    def x(v):
        return X0 + (X1 - X0) * max(0, min(1, v / top))
    o = [f'<svg class="pc-gauge" viewBox="0 0 {W} 90" role="img" aria-label="{esc(L(lang, "pc.gauge.aria"))}">']
    o.append(f'<line x1="{X0}" y1="40" x2="{X1}" y2="40" class="pc-g-axis"/>')
    if isinstance(b.get("lo"), (int, float)) and isinstance(b.get("hi"), (int, float)):
        o.append(f'<rect x="{x(b["lo"]):.1f}" y="30" width="{x(b["hi"]) - x(b["lo"]):.1f}" height="20" rx="4" class="pc-g-band"/>')
        o.append(f'<text x="{x(b["lo"]):.1f}" y="24" class="pc-g-lbl" text-anchor="middle">${b["lo"]:g}</text>')
        o.append(f'<text x="{x(b["hi"]):.1f}" y="24" class="pc-g-lbl" text-anchor="middle">${b["hi"]:g}</text>')
    if isinstance(b.get("mid"), (int, float)):
        o.append(f'<line x1="{x(b["mid"]):.1f}" y1="28" x2="{x(b["mid"]):.1f}" y2="52" class="pc-g-mid"/>')
        o.append(f'<text x="{x(b["mid"]):.1f}" y="24" class="pc-g-lbl pc-g-strong" text-anchor="middle">${b["mid"]:g}</text>')
    # 가까운 시나리오 눈금은 눈금은 따로, 글자는 한 줄로 묶는다(2026-10-23 F2). 줄 엇갈림은 모바일에서
    # 글자 크기(14)가 줄 간격(11)보다 커 '약세 $3.2'·'기본 $24' 가 여전히 겹쳤다(390px 실측).
    groups = []
    for s in sorted([s for s in d["scen"] if isinstance(s.get("vps"), (int, float))], key=lambda s: s["vps"]):
        xv = x(s["vps"])
        if groups and xv - groups[-1][0][0] < SCEN_GAP:
            groups[-1].append((xv, s))
        else:
            groups.append([(xv, s)])
    right = [X0 - 10, X0 - 10]          # 줄(0·1)마다 이미 쓴 글자의 오른쪽 끝
    for g in groups:
        x0 = g[0][0]
        label = " · ".join(f'{s["ko"]} ${s["vps"]:g}' for _, s in g)
        w = label_w(label)
        start = x0 < 48 or len(g) > 1                         # 왼쪽 끝·묶음은 첫 눈금에서 왼쪽 정렬
        lx = max(x0 - 4, X0) if start else x0
        left = lx if start else lx - w / 2
        row = 0 if left > right[0] + 6 else 1                 # 앞 글자와 닿으면 둘째 줄로
        right[row] = left + w
        for xv, _ in g:
            o.append(f'<line x1="{xv:.1f}" y1="52" x2="{xv:.1f}" y2="{58 + row * 14}" class="pc-g-tick"/>')
        o.append(f'<text x="{lx:.1f}" y="{70 + row * 14}" class="pc-g-sm" '
                 f'text-anchor="{"start" if start else "middle"}">{esc(label)}</text>')
    if isinstance(p, (int, float)):
        o.append(f'<circle cx="{x(p):.1f}" cy="40" r="7" class="pc-g-price"/>')
        o.append(f'<text x="{min(x(p), X1 - 30):.1f}" y="86" class="pc-g-lbl pc-g-strong" text-anchor="middle">{esc(L(lang, "pc.gauge.price", p=f"{p:g}"))}</text>')
    o.append(f'<text x="{X0}" y="50" class="pc-g-sm" text-anchor="start" dy="-12">$0</text>')
    o.append(f'<text x="{X1}" y="60" class="pc-g-sm" text-anchor="end">${top}</text>')
    o.append(f'<text x="{X1}" y="10" class="pc-mark" text-anchor="end">{MARK}</text>')
    o.append("</svg>")
    return "".join(o)


def prob_bar(d, lang="ko"):
    hist = d.get("history") or []
    base = None
    run_id = d["run"]["id"]
    monthly = [h for h in hist if "event" not in str(h.get("run_id", ""))]
    if len(monthly) >= 2:
        base = monthly[-2]
    cells = []
    for s in d["scen"]:
        pr = s.get("prob")
        if not isinstance(pr, (int, float)):
            continue
        dlt = ""
        if base and isinstance((base.get("probs") or {}).get(s["key"]), (int, float)):
            dd = round((pr - base["probs"][s["key"]]) * 100)
            if dd:
                dlt = f'<i class="pc-{"up" if dd > 0 else "down"}">{"▲" if dd > 0 else "▼"}{abs(dd)}</i>'
        cells.append(f'<span class="pc-pb pc-pb-{s["key"]}" style="flex:{pr:.3f}">'
                     f'{esc(s["ko"])} {pr * 100:.0f}{dlt}</span>')
    lbl = esc(L(lang, "pc.prob.vs", r=base["run_id"])) if base else ""
    return (f'<div class="pc-probs" aria-label="{esc(L(lang, "pc.prob.aria"))}">{"".join(cells)}</div>'
            f'<div class="pc-sub">{esc(L(lang, "pc.prob.label"))} · {lbl}</div>')


def spark(series, w=84, h=14):
    pts = [(i, v) for i, v in enumerate(series) if isinstance(v, (int, float))]
    if len(pts) < 2:
        return f'<svg class="pc-spark" viewBox="0 0 {w} {h}" aria-hidden="true"></svg>'
    vs = [v for _, v in pts]
    lo, hi = min(vs), max(vs)
    n = max(1, len(series) - 1)
    path = " ".join(f'{"M" if k == 0 else "L"}{i / n * (w - 4) + 2:.1f},{h - 3 - (0 if hi == lo else (v - lo) / (hi - lo)) * (h - 6):.1f}'
                    for k, (i, v) in enumerate(pts))
    return f'<svg class="pc-spark" viewBox="0 0 {w} {h}" aria-hidden="true"><path d="{path}"/></svg>'


ARROW = {"up": "↗", "down": "↘", "flat": "→", "none": ""}


def cockpit_html(d, lang="ko"):
    import i18n
    r = d["run"]

    def md(x):
        return mmdd(x) if lang == "ko" else i18n.md(lang, x)
    tr = (d["triggers"] or [{}])[0] if d["triggers"] else None
    eng_cls = "ok" if r["engineOk"] and not r["overdue"] and not r["stale"] else "warn"
    if r["overdue"] > 0:
        eng_txt = L(lang, "pc.eng.overdue", n=r["overdue"])
    elif r["stale"]:
        eng_txt = L(lang, "pc.eng.stale")
    else:
        eng_txt = L(lang, "pc.eng.ok", e=r["engine"])
    v_ok, v_n = r["verify"]
    au = r.get("audit")
    audit_html = ("" if not au else
                  L(lang, "pc.status.audit_bad_html", k=au["bad"]) if au["bad"] else
                  L(lang, "pc.status.audit_html", ok=au["ok"], n=au["n"]))
    trig = (L(lang, "pc.status.trigger_html", name=C(lang, short_name(tr["name"])), when=esc(tr["when"]))
            if tr else "")
    h = [f'<div class="pc" id="pcRoot" data-pc-run="{esc(r["id"])}">']
    h.append(f'<div class="pc-note">{esc(L(lang, "pc.disclaimer"))}</div>')
    h.append(f'<div class="pc-status"><span class="pc-dot pc-dot-{eng_cls}" aria-hidden="true"></span>'
             f'<span class="pc-status-t">'
             + L(lang, "pc.status.line_html", run=esc(r["id"]), date=md(r["date"]), eng=esc(eng_txt),
                 ok=v_ok, n=v_n, next=md(r["next"]))
             + audit_html + f'{trig}</span>'
             f'<button class="pc-search-btn" id="pcSearchBtn" type="button" aria-label="{esc(L(lang, "pc.search.aria_btn"))}">'
             f'<span>{esc(L(lang, "pc.search.btn"))}</span><kbd>/</kbd></button></div>')
    h.append('<div class="pc-search" id="pcSearch" hidden><input id="pcQ" type="search" autocomplete="off" '
             f'placeholder="{esc(L(lang, "pc.search.ph"))}" aria-label="{esc(L(lang, "pc.search.aria"))}">'
             '<div class="pc-results" id="pcResults" role="listbox"></div></div>')
    # ① ②
    b = d["band"]
    band_txt = (L(lang, "pc.band", lo=f'{b["lo"]:g}', hi=f'{b["hi"]:g}', mid=f'{b["mid"]:g}')
                if all(isinstance(b.get(k), (int, float)) for k in ("lo", "hi", "mid")) else L(lang, "pc.band_none"))
    price = d["price"]
    h.append('<div class="pc-grid">')
    h.append(f'<section class="pc-card pc-c1" aria-labelledby="pcH1"><h3 id="pcH1">{esc(L(lang, "pc.h1"))}</h3>'
             + gauge_svg(d, lang) + f'<div class="pc-sub">{esc(band_txt)} · '
             + esc(L(lang, "pc.price_asof", p=price.get("v"), d=md(price.get("date")))) + '</div>'
             + prob_bar(d, lang) + '</section>')
    blocks = []
    for bl in d.get("delta") or [{"id": r["id"], "kind": "", "lines": r["summary"]}]:
        items = "".join(f'<li>{C(lang, s)}</li>' for s in bl["lines"][:3]) or f'<li>{esc(L(lang, "pc.delta.none"))}</li>'
        blocks.append(f'<div class="pc-dblk"><div class="pc-dlbl"><b>{esc(bl["id"])}</b> {esc(bl["kind"])}</div>'
                      f'<ul class="pc-delta">{items}</ul></div>')
    h.append(f'<section class="pc-card pc-c2{" pc-c2-two" if len(blocks) > 1 else ""}" aria-labelledby="pcH2">'
             f'<h3 id="pcH2">{esc(L(lang, "pc.h2"))}'
             f'<button class="pc-more pc-more-h" type="button" data-pc-go="changelog">{esc(L(lang, "pc.h2_more"))}</button></h3>'
             f'{"".join(blocks)}</section>')
    # ③ ④
    rows = []
    for a in d["axes"]:
        pct = a["avg"]
        c = a["counts"]
        cnt = " · ".join(f"{L(lang, 'pc.st_short.' + SHOWN_CLS.get(k, 'wait'))} {c[k]}" for k in SHOWN
                         if c.get(k) and not (a.get("met") and k == MET))
        if a.get("met"):
            cnt = L(lang, "pc.st.met") + (" · " + cnt if cnt else "")
        rows.append(f'<button class="pc-axis" type="button" data-pc-go="milestones" data-pc-axis="{esc(a["key"])}">'
                    f'<span class="pc-axis-n">{esc(a["ko"])}</span>'
                    f'<span class="pc-bar"><i style="width:{0 if pct is None else round(pct * 100)}%"></i></span>'
                    f'<span class="pc-axis-c">{"—" if pct is None else str(round(pct * 100)) + "%"}'
                    + esc(L(lang, "pc.measured", m=a["measured"], n=a["n"])) + f' · {esc(cnt)}</span></button>')
    h.append(f'<section class="pc-card pc-c3" aria-labelledby="pcH3"><h3 id="pcH3">{esc(L(lang, "pc.h3"))}'
             f'<span class="pc-tag">{esc(L(lang, "pc.h3_tag"))}</span></h3>' + "".join(rows) + '</section>')
    tiles = []
    for t in d["tiles"]:
        yoy = t.get("yoy")
        yoy_html = ("" if yoy is None else
                    f' <em class="pc-yoy">{esc(L(lang, "pc.yoy", p=("+" if yoy >= 0 else "−") + str(round(abs(yoy) * 100)) + "%"))}</em>')
        tag = t.get("mk") or L(lang, "pc.o.disc" if t.get("originId") == "auto" else "pc.o.probe")
        tiles.append(f'<button class="pc-tile" type="button" data-pc-go="fin" data-pc-row="{esc(t["id"])}">'
                     f'<span class="pc-tile-l">{esc(t["label"])} <em>{esc(t["q"])}</em></span>'
                     f'<span class="pc-tile-v">{esc(t["value"])} <i class="pc-{t["dir"]}" title="{esc(L(lang, "pc.qoq"))}">'
                     f'{ARROW[t["dir"]]}</i>{yoy_html}</span>'
                     f'{spark(t["series"])}<span class="pc-tile-o">{esc(tag)}</span></button>')
    h.append(f'<section class="pc-card pc-c4" aria-labelledby="pcH4"><h3 id="pcH4">{esc(L(lang, "pc.h4"))}'
             f'<span class="pc-tag">{esc(L(lang, "pc.h4_tag"))}</span></h3><div class="pc-tiles">{"".join(tiles)}</div>'
             f'<div class="pc-mark-row">{MARK}</div></section>')
    # ⑤
    trs = []
    for t in (d["triggers"] or [])[:3]:
        trs.append(f'<button class="pc-trig" type="button" data-pc-open="triggers" data-pc-id="{esc(t["id"])}">'
                   f'<span class="pc-trig-d">{esc(t["when"])}</span>'
                   f'<span class="pc-trig-n"><b>{esc(t["id"])}</b> {C(lang, t["name"])}</span>'
                   f'<span class="pc-trig-e">{C(lang, t["expected"])}</span></button>')
    h.append(f'<section class="pc-card pc-c5" aria-labelledby="pcH5"><h3 id="pcH5">{esc(L(lang, "pc.h5"))}'
             f'<span class="pc-tag">{esc(L(lang, "pc.h5_tag"))}</span></h3><div class="pc-trigs">{"".join(trs)}</div></section>')
    h.append('</div>')
    # 패널 · 서랍
    tabs = "".join(f'<button class="pc-seg" type="button" role="tab" data-pc-panel="{p["id"]}" aria-selected="false">'
                   f'<kbd>{i + 1}</kbd>{esc(p["ko"])}</button>' for i, p in enumerate(d["panels"]))
    h.append(f'<div class="pc-segs" role="tablist" aria-label="{esc(L(lang, "pc.segs_aria"))}">{tabs}</div>')
    h.append('<div class="pc-panel" id="pcPanel" role="tabpanel"></div>')
    h.append('<aside class="pc-drawer" id="pcDrawer" aria-hidden="true" tabindex="-1">'
             f'<div class="pc-drawer-h"><button type="button" class="pc-nav" data-pc-step="-1" aria-label="{esc(L(lang, "pc.prev"))}">←</button>'
             f'<button type="button" class="pc-nav" data-pc-step="1" aria-label="{esc(L(lang, "pc.next"))}">→</button>'
             '<span class="pc-drawer-t" id="pcDrawerT"></span>'
             f'<button type="button" class="pc-x" id="pcDrawerX" aria-label="{esc(L(lang, "pc.close"))}">✕</button></div>'
             '<div class="pc-drawer-b" id="pcDrawerB"></div></aside>')
    h.append('<div class="pc-scrim" id="pcScrim" hidden></div>')
    h.append('</div>')
    return "".join(h)


def short_name(name):
    """트리거 이름의 앞부분 — 'Starship Flight 15 — …' → 'Starship Flight 15'."""
    return re.split(r"\s+[—–-]\s+|\s*·\s*|\(", name or "")[0].strip()[:40]


def render(ar, today=None, lang="ko", **kw):
    """→ (관제판 HTML, PROBE_DATA, 보고서 덩어리). lang 은 i18n.LANGS 중 하나(기본 ko)."""
    data, reports = build(ar, today=today, lang=lang, **kw)
    return cockpit_html(data, lang), data, reports
