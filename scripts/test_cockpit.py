#!/usr/bin/env python3
"""
관제실 v2 테스트 (2026-10-23) — probe_cockpit(데이터·관제판) + 진척 계산
화면 상호작용(패널·서랍·검색·딥링크·한 화면 단언)은 Playwright 스크립트가 맡는다.
실행: python scripts/test_cockpit.py
"""
import json
import re
import sys
import unittest
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))

import agent_report as ar      # noqa: E402
import probe_cockpit as pc     # noqa: E402
import probe_gate as g         # noqa: E402

AXIS_KEY = re.compile(r"[A-E]_[a-z]+")


class ProgressCalcTest(unittest.TestCase):
    """진척 숫자화 — op 별 계산, 복합(AND) = 최솟값, 결측은 None(0 으로 채우지 않는다)."""

    def p(self, cur, tgt, op=">="):
        return ar.part_pct({"current_num": cur, "target_num": tgt, "op": op})

    def test_ge(self):
        self.assertAlmostEqual(self.p(1360, 2000), 0.68)
        self.assertEqual(self.p(69, 60), 1.0)                 # 넘으면 1 로 자른다

    def test_le_is_reverse(self):
        self.assertEqual(self.p(51.1, 50, "<="), 50 / 51.1)    # 목표 이하가 좋은 방향
        self.assertEqual(self.p(40, 50, "<="), 1.0)
        self.assertAlmostEqual(self.p(10.8, 1, "<="), 1 / 10.8)

    def test_threshold_ops(self):
        self.assertEqual(self.p(-7, 0, ">"), 0.0)
        self.assertEqual(self.p(431, 0, ">"), 1.0)
        self.assertEqual(self.p(0, 0, "=="), 1.0)

    def test_missing_is_none(self):
        self.assertIsNone(self.p(None, 30))
        self.assertIsNone(ar.part_pct({"current_num": True, "target_num": 1}))

    def test_and_is_min_and_none_propagates(self):
        m = {"progress": {"parts": [{"current_num": 1360, "target_num": 2000, "op": ">="},
                                    {"current_num": 69, "target_num": 60, "op": ">="}]}}
        self.assertAlmostEqual(ar.milestone_pct(m), 0.68)
        m["progress"]["parts"].append({"current_num": None, "target_num": 1, "op": ">="})
        self.assertIsNone(ar.milestone_pct(m))
        self.assertIsNone(ar.milestone_pct({"progress": None, "progress_parts": []}))


class FormatTest(unittest.TestCase):
    def test_korean_units(self):
        self.assertEqual(pc.usd_m_ko(14575), "$145.8억")
        self.assertEqual(pc.usd_m_ko(-9962), "−$99.6억")
        self.assertEqual(pc.usd_m_ko(None), "—")
        self.assertEqual(pc.man_ko(13.6), "1,360만")

    def test_short_axis(self):
        axes = {"A_starlink": "축 A — Starlink(Connectivity)", "C_ai": "축 C — AI / 컴퓨트(SI)",
                "E_external": "축 E — 외부(규제·궤도환경·지정학·머스크)"}
        self.assertEqual([pc.short_axis(axes, k) for k in axes], ["Starlink", "AI 컴퓨트", "외부"])
        self.assertEqual(pc.short_axis({}, "D_finance"), "재무")


class CockpitRealTest(unittest.TestCase):
    """실제 판단층으로 — 매월 바뀌므로 '항상 참'인 것만 본다."""

    @classmethod
    def setUpClass(cls):
        cls.html, cls.data, cls.reps = pc.render(ar, today=date(2026, 10, 23))
        cls.blob = json.dumps(cls.data, ensure_ascii=False)

    def test_size_budget(self):
        self.assertLessEqual(len(self.blob.encode("utf-8")), 400 * 1024)

    def test_no_machine_keys_anywhere(self):
        everything = self.html + self.blob + json.dumps(self.reps, ensure_ascii=False)
        self.assertEqual(AXIS_KEY.findall(everything), [])

    def test_first_screen_answers_five_questions(self):
        for h in ("① 가격 vs 가정 가치", "② 이번 회차에 바뀐 것", "③ 5축 진척", "④ KPI", "⑤ 다음에 볼 것"):
            self.assertIn(h, self.html)
        self.assertIn(pc.DISCLAIMER, self.html)
        self.assertEqual(self.html.count('class="pc-seg"'), 7)

    def test_no_target_price_language(self):
        plain = re.sub(r"<[^>]+>", "\n", self.html)
        self.assertEqual(g.reco_text_hits(plain), [])
        for w in ("상승여력", "상승 여력", "목표주가"):
            self.assertNotIn(w, plain)
        for r in self.reps:
            for s in r["sections"]:
                self.assertEqual(g.reco_text_hits(re.sub(r"<[^>]+>", "\n", s["html"])), [], s["title"])

    def test_withdrawn_titles_never_rendered(self):
        import companion_essays as ce
        pages = [("x", self.html + self.blob)]
        self.assertEqual(ce.html_leaks(ce.load_essays(), pages), [])

    def test_search_index_covers_all_kinds(self):
        kinds = {s["kind"] for s in self.data["search"]}
        for k in ("이정표", "사건", "보고서", "변화 이력", "출처"):
            self.assertIn(k, kinds, json.dumps(self.data.get("budget"), ensure_ascii=False)
                          + f" · 출처 행 {len(self.data.get('sources') or [])}"
                          + f" · 주장 있는 행 {sum(1 for s in self.data.get('sources') or [] if s.get('claims'))}")
        self.assertTrue(all(re.match(r"^(milestones|events|report|changelog|sources|triggers)/", s["anchor"])
                            for s in self.data["search"]))

    def test_every_milestone_has_parts_and_history(self):
        for m in self.data["milestones"]:
            self.assertTrue(m["parts"], m["id"])
            self.assertTrue(m["history"], m["id"])
            if m["pct"] is None:      # 측정 불가면 조건별 사유가 있어야 한다
                self.assertTrue(any(p["reason"] for p in m["parts"] if p["cur"] is None), m["id"])

    def test_missing_values_are_dashes(self):
        for r in self.data["fin"]["rows"]:
            for c in r["cells"]:
                if c["v"] is None:
                    self.assertEqual(c["t"], "—")


class SectionSplitTest(unittest.TestCase):
    def test_split_and_toc(self):
        md = chr(10).join(["# 제목", "서문", "## 0. 지난 회차 대비 무엇이 바뀌었는가 (델타)", "본문",
                           "## PHASE 1 — 현재 해부 (3Q26)", "해부"])
        secs = pc.split_sections(md)
        self.assertEqual([t for t, _ in secs], ["개요", "0. 지난 회차 대비 무엇이 바뀌었는가 (델타)",
                                                 "PHASE 1 — 현재 해부 (3Q26)"])
        self.assertEqual(pc.toc_label(secs[2][0]), "PHASE 1")
        self.assertEqual(pc.toc_label(secs[1][0]), "0 지난 회차 대비 무엇이 바뀌었는가")


class DecisionsTest(unittest.TestCase):
    """대표님 결정(2026-10-23 12:30) — F1 화면 상태 생성 · ② 두 블록 · KPI 계산/S-1 표식."""

    T = date(2026, 10, 23)

    def test_met_before_judgment_year_is_generated_from_state(self):
        self.assertEqual(pc.shown_status("진행", 1.0, 2027, self.T), pc.MET)
        self.assertEqual(pc.shown_status("진행", 0.99, 2027, self.T), "진행")     # 100% 미만은 진행
        self.assertEqual(pc.shown_status("진행", 1.0, 2026, self.T), "진행")      # 판정 연도면 진행
        self.assertEqual(pc.shown_status("달성", 1.0, 2027, self.T), "달성")      # 판정이 난 것은 그대로
        self.assertEqual(pc.shown_status("진행", None, 2027, self.T), "진행")     # 측정 불가는 충족 아님

    def test_axis_met_only_when_every_measured_milestone_met(self):
        ms = [{"axis": "E", "pct": 1.0, "status": "진행", "shown": pc.MET},
              {"axis": "E", "pct": None, "status": "미판정", "shown": "미판정"}]
        a = pc.axis_rows({"axes": {"E_external": "축 E — 외부"}}, ms)[0]
        self.assertTrue(a["met"])
        ms.append({"axis": "E", "pct": 0.5, "status": "진행", "shown": "진행"})
        self.assertFalse(pc.axis_rows({"axes": {"E_external": "축 E — 외부"}}, ms)[0]["met"])

    def test_real_state_marks_met_milestones(self):
        _, data, _ = pc.render(ar, today=self.T)
        for m in data["milestones"]:
            exp = m["pct"] is not None and m["pct"] >= 1 and m["status"] == "진행" and int(m["year"]) > 2026
            self.assertEqual(m["shown"] == pc.MET, exp, m["id"])
            self.assertEqual(m["cls"] == "met", exp, m["id"])

    def test_delta_two_blocks_for_event_run(self):
        st = {"run": {"run_id": "2026-10-23-event", "mode": "event", "summary": ["a", "b", "c", "d"],
                      "previous_monthly_run_id": "2026-10"},
              "run_history": [{"run_id": "2026-10", "summary": ["m1", "m2"]}]}
        bl = pc.delta_blocks(st, ar)
        self.assertEqual([(b["id"], b["kind"]) for b in bl], [("2026-10-23-event", "사건 회차"), ("2026-10", "직전 월간 회차")])
        self.assertEqual(bl[0]["lines"], ["a", "b", "c"])            # 최대 3줄
        self.assertEqual(bl[1]["lines"], ["m1", "m2"])
        st["run"]["mode"] = "monthly"
        self.assertEqual(len(pc.delta_blocks(st, ar)), 1)            # 월간 회차면 하나

    def test_kpi_marks_derived_and_s1(self):
        kpi = {"auto": {"quarters": [
            {"quarter": "1Q26", "end": "2026-03-31", "revenue_usd_m": 4694,
             "src": {"revenue_usd_m": {"how": "누적 2026-01-01~2026-06-30 − 기간 2026-04-01~2026-06-30", "derived": True}}},
            {"quarter": "4Q25", "end": "2025-12-31", "revenue_usd_m": None, "src": {"revenue_usd_m": {"note": "없음"}}},
            {"quarter": "2Q26", "end": "2026-06-30", "revenue_usd_m": 7814, "src": {"revenue_usd_m": {"how": "분기 보고값"}}}]}}
        st = {"kpi_history": [{"quarter": "4Q25", "period_end": "2025-12-31", "revenue_usd_m": 4100,
                               "fin_source": "https://www.sec.gov/s1", "fin_note": "FY2025 − 9M2025"}]}
        rev = {r["id"]: r for r in pc.kpi_series(kpi, st)["rows"]}["revenue"]
        cells = dict(zip(pc.kpi_series(kpi, st)["cols"], rev["cells"]))
        self.assertEqual((cells["1Q26"]["mk"], cells["2Q26"]["mk"]), ("계산", ""))
        self.assertEqual((cells["4Q25"]["v"], cells["4Q25"]["mk"]), (4100, "S-1"))
        self.assertEqual(cells["4Q25"]["src"]["url"], "https://www.sec.gov/s1")
        st["kpi_history"][0].pop("fin_source")                     # 출처 없는 기입값은 쓰지 않는다
        rev = {r["id"]: r for r in pc.kpi_series(kpi, st)["rows"]}["revenue"]
        self.assertIsNone(dict(zip(pc.kpi_series(kpi, st)["cols"], rev["cells"]))["4Q25"]["v"])


class BudgetTest(unittest.TestCase):
    """2026-10-27: 같은 날 둘째 사건 보고서가 PROBE_DATA 를 407KB 로 밀어 selftest 실패 → 엔진 산출물 미게시.
    보고서는 사건마다 늘어난다 — 예산을 넘으면 정해 둔 순서로 덜어낸다."""

    def _data(self, ids, per=60_000):
        search = [{"anchor": f"report/{r}:s0", "title": r, "text": "t", "full": "가" * (per // 3)} for r in ids]
        return {"search": search, "sources": [{"claims": [{"text": "x"}] * 30, "n": 30}]}

    def test_order_old_events_then_old_monthly(self):
        ids = ["2026-09", "2026-10", "2026-10-23-event", "2026-10-26-event", "2026-10-27-event", "2026-10-27-event-r2"]
        d = self._data(ids)
        trimmed = pc.fit_budget(d, ids, budget=260_000)
        self.assertEqual(trimmed[:2], ["full:2026-10-23-event", "full:2026-10-26-event"])
        kept = {e["title"] for e in d["search"] if "full" in e}
        self.assertTrue({"2026-10", "2026-10-27-event", "2026-10-27-event-r2"} <= kept)   # 최신 월간 + 최신 사건 2
        self.assertLessEqual(len(json.dumps(d, ensure_ascii=False).encode()), 260_000 + 200)

    def test_floor_does_not_grow_with_old_reports(self):
        """2026-11-03: 11월 월간이 들어오자 ①~③을 다 덜어도 434KB — 덜어낼 순서를 끝까지 정해 둔다.
        옛 보고서가 아무리 쌓여도 마지막 단계까지 가면 검색·출처에 옛 보고서 몫이 남지 않아야 한다(바닥이 고정)."""
        def mk(n_old):
            ids = [f"2026-0{1 + i % 8}-{10 + i:02d}-event" for i in range(n_old)] + ["2026-11", "2026-11-02-event", "2026-11-03-event"]
            search, sources = [], []
            for r in ids:
                search += [{"anchor": f"report/{r}:s{k}", "title": r, "text": "가" * 200, "full": "나" * 900} for k in range(10)]
                sources += [{"id": f"{r}-{k}", "url": f"https://x/{r}/{k}", "n": 1,
                             "claims": [{"where": f"보고서 {r} · 절", "text": "다" * 120}]} for k in range(10)]
            search += [{"anchor": f"sources/{x['id']}", "title": x["url"], "text": "t"} for x in sources]
            return {"search": search, "sources": sources}, ids
        sizes = []
        for n in (10, 40):
            d, ids = mk(n)
            pc.fit_budget(d, ids, budget=1)
            sizes.append(len(json.dumps(d, ensure_ascii=False).encode()))
            self.assertFalse(any("event" in e["anchor"] and not any(k in e["anchor"] for k in ids[-3:]) for e in d["search"]))
        self.assertLess(abs(sizes[1] - sizes[0]), 2000)                # 옛 보고서 10 → 40 이어도 바닥은 그대로

    def test_bound_is_guaranteed_even_when_newest_reports_are_huge(self):
        """2026-11-09: 11/06·07·08 사건 보고서 3편이 예산(420KB, 단계 소진)에 막혀 미게시 — 최신 보고서·출처 자체가
        커지면 '바닥'도 오른다. 마지막 단계는 검색 입구를 우선순위대로 덜어 **예산을 보장**해야 한다."""
        ids = ["2026-11", "2026-11-05-event", "2026-11-06-event", "2026-11-08-event"]
        search = [{"anchor": f"report/{r}:s{k}", "title": r, "text": "가" * 300, "full": "나" * 20_000}
                  for r in ids for k in range(8)]
        sources = [{"id": f"s{k}", "date": f"2026-10-{1 + k % 28:02d}", "url": f"https://x/{k}", "n": 3,
                    "claims": [{"where": "보고서 2026-11 · 절", "text": "다" * 400}] * 3} for k in range(200)]
        search += [{"anchor": f"sources/s{k}", "title": "t", "text": "라" * 200} for k in range(200)]
        d = {"search": search, "sources": sources, "milestones": [{"t": "마" * 200}] * 30}
        pc.fit_budget(d, ids, budget=150_000)
        self.assertLessEqual(len(json.dumps(d, ensure_ascii=False).encode()), 150_000)
        self.assertFalse(d["budget"]["over"])
        self.assertEqual(len(d["milestones"]), 30)                       # 화면 요소(이정표)는 건드리지 않는다
        firsts = {e["anchor"].split(":")[0] for e in d["search"] if e["anchor"].startswith("report/")}
        # 최신 월간 + 최신 사건 2 는 검색 입구 하나씩 남는다(옛 보고서는 앞 단계 설계대로 목록·본문으로만 읽힌다)
        self.assertEqual(firsts, {"report/2026-11", "report/2026-11-06-event", "report/2026-11-08-event"})

    def test_guarantee_stage_keeps_every_kind_searchable(self):
        """2026-11-14: 11/14 사건 회차(58KB 초과)에서 보장 단계가 출처·사건·이정표 검색 입구를 통째로 지워
        '검색 색인은 모든 종류를 덮는다' selftest 가 실패 → 관문을 통과한 보고서가 main 에 못 들어갔다.
        예산이 허락하는 한 종류마다 몇 건은 남아야 한다 — 그리고 정말 좁으면 바닥 없이도 예산은 지킨다."""
        ids = ["2026-11", "2026-11-11-event", "2026-11-14-event"]

        def mk():
            search = [{"anchor": f"report/{r}:s{k}", "title": r, "text": "가" * 150, "full": "나" * 900}
                      for r in ids for k in range(6)]
            for pref, n, size in (("sources/", 170, 80), ("events/", 37, 70), ("milestones/", 29, 100),
                                  ("triggers/", 15, 250), ("changelog/", 16, 230)):
                search += [{"anchor": f"{pref}x{k}", "title": "t", "text": "다" * size} for k in range(n)]
            return {"search": search, "sources": [], "milestones": [{"t": "마" * 300}] * 20}

        d = mk()
        full = len(json.dumps(d, ensure_ascii=False).encode())
        budget = full - 62_000                                         # 출처·사건·이정표를 다 덜어야 닿는 만큼 초과
        pc.fit_budget(d, ids, budget=budget)
        self.assertLessEqual(d["budget"]["bytes"], budget)             # 함수가 잰 크기(덜어낸 기록 칸을 싣기 전)
        self.assertFalse(d["budget"]["over"])
        kinds = {e["anchor"].split("/")[0] for e in d["search"]}
        self.assertEqual(kinds, {"report", "sources", "events", "milestones", "triggers", "changelog"})
        for pref in ("sources/", "events/", "milestones/"):
            self.assertGreaterEqual(sum(e["anchor"].startswith(pref) for e in d["search"]), pc.SEARCH_FLOOR, pref)
            self.assertIn(f"{pref}x0", {e["anchor"] for e in d["search"]})   # 남는 것은 앞쪽(최신) 건
        d = mk()
        pc.fit_budget(d, ids, budget=27_000)                           # 바닥을 지킬 수 없을 만큼 좁으면 — 예산이 이긴다
        self.assertLessEqual(d["budget"]["bytes"], 27_000)
        self.assertFalse(d["budget"]["over"])
        self.assertLess(sum(not e["anchor"].startswith("report/") for e in d["search"]), 5 * pc.SEARCH_FLOOR)

    def test_no_kind_emptied_while_cheaper_cuts_remain(self):
        """2026-12-22: 바닥 3 바퀴로 모자라자 바닥 없는 바퀴가 우선순위 맨 앞 '출처' 검색 입구를 통째로 지웠다
        (최신 보고서 검색 본문 수 KB 가 남아 있었는데도) → selftest 실패로 데일리 정지. 더 싼 덜기(바닥 1 ·
        검색 본문 · 검색이 가리키지 않는 옛 출처 행)가 남아 있으면 종류를 비우지 않는다."""
        ids = ["2026-12", "2026-12-19-event", "2026-12-22-event"]

        def mk(floor_only=False):
            search = [{"anchor": f"report/{r}:s0", "title": r, "text": "가" * 150}
                      if floor_only else
                      {"anchor": f"report/{r}:s0", "title": r, "text": "가" * 150, "full": "나" * 3000} for r in ids]
            for pref, n in (("sources/", 50), ("events/", 10), ("milestones/", 10), ("triggers/", 10), ("changelog/", 10)):
                search += [{"anchor": f"{pref}s{k}", "title": "t", "text": "다" * 80} for k in range(1 if floor_only else n)]
            sources = [{"id": f"s{k}", "date": f"2026-{1 + k % 12:02d}-01", "url": f"https://x/{k}", "n": 1,
                        "claims": [{"where": "", "text": "라" * 90}]} for k in range(100)]
            return {"search": search, "sources": sources}

        budget = len(json.dumps(mk(floor_only=True), ensure_ascii=False).encode()) + 2000
        d = mk()
        pc.fit_budget(d, ids, budget=budget)
        self.assertFalse(d["budget"]["over"])
        self.assertLessEqual(d["budget"]["bytes"], budget)
        kinds = {e["anchor"].split("/")[0] for e in d["search"]}
        self.assertEqual(kinds, {"report", "sources", "events", "milestones", "triggers", "changelog"}, d["budget"])
        self.assertEqual(len(d["sources"]), 100)                         # 본문 덜기로 충분하면 출처 행은 그대로
        self.assertIn("sources/s0", {e["anchor"] for e in d["search"]})

    def test_render_wired(self):
        """render() 가 예산 맞추기를 실제로 거친다(배선) — 예산을 낮추면 덜어낸 기록이 데이터에 남고 상한 안이다."""
        from unittest import mock
        with mock.patch.object(pc, "PAYLOAD_BUDGET", 200 * 1024):
            html, data, reps = pc.render(ar, today=date(2026, 10, 27))
        self.assertIn("budget", data)
        self.assertTrue(data["budget"]["trimmed"])

    def test_under_budget_untouched(self):
        ids = ["2026-10", "2026-10-27-event"]
        d = self._data(ids, per=3000)
        self.assertEqual(pc.fit_budget(d, ids), [])
        self.assertNotIn("budget", d)

    def test_claims_capped_but_count_kept(self):
        ids = ["2026-10"]
        d = self._data(ids, per=300)
        d["sources"] = [{"claims": [{"text": "가" * 150}] * 40, "n": 40} for _ in range(30)]
        pc.fit_budget(d, ids, budget=150_000)
        self.assertTrue(all(len(x["claims"]) <= 12 for x in d["sources"]))
        self.assertEqual(d["sources"][0]["n"], 40)


class EngineOutcomeTest(unittest.TestCase):
    """엔진 상태 — 실패 뒤 그 날짜 이후 관측이 게시됐으면 '보류 후 게시'(2026-11-03, 11/01 월간 보류 → 11/03 게시)."""

    def test_outcomes(self):
        f = {"conclusion": "failure", "created_at": "2026-11-01T05:57:42Z"}
        self.assertEqual(pc.engine_outcome(f, "2026-10-28"), "failure")
        self.assertEqual(pc.engine_outcome(f, "2026-11-01"), "superseded")
        self.assertEqual(pc.engine_outcome(f, "2026-11-03"), "success")       # 11/03 사건 회차가 그 뒤 새 관측을 냈다
        self.assertEqual(pc.engine_outcome(f, None), "failure")
        self.assertEqual(pc.engine_outcome({"conclusion": "success", "created_at": "x"}, "2020-01-01"), "success")
        self.assertEqual(pc.engine_outcome({}, "2026-11-01"), "none")
        self.assertEqual(pc.engine_outcome({"conclusion": "action_required"}, "2026-11-01"), "none")

    def test_kst_date_boundary(self):
        late = {"conclusion": "failure", "created_at": "2026-11-01T15:30:00Z"}     # KST 11/02 00:30
        self.assertEqual(pc.engine_outcome(late, "2026-11-01"), "failure")
        early = {"conclusion": "failure", "created_at": "2026-10-31T16:00:00Z"}    # KST 11/01 01:00
        self.assertEqual(pc.engine_outcome(early, "2026-11-01"), "superseded")

    def test_run_info_wired(self):
        watch = {"engine": {"last_run": {"conclusion": "failure", "created_at": "2026-11-01T05:57:42Z"}}}
        r = pc.run_info({"run": {"run_id": "2026-11", "run_date": "2026-11-01"}}, watch, {}, date(2026, 11, 3))
        self.assertEqual((r["engine"], r["engineOk"]), ("보류 후 게시", True))
        r = pc.run_info({"run": {"run_id": "2026-10-28-event", "run_date": "2026-10-28"}}, watch, {},
                        date(2026, 11, 3))
        self.assertEqual((r["engine"], r["engineOk"]), ("실패", False))
        r = pc.run_info({"run": {"run_date": "2026-11-01"}}, watch, {}, date(2026, 11, 3), lang="en")
        self.assertEqual(r["engine"], "held, then published")


if __name__ == "__main__":
    unittest.main(verbosity=2)
