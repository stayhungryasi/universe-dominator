# Changelog — 지난달 대비 변화만 누적

1~60회차(2026-09 ~ 2026-12-26-event-r3) 기록은 `reports/changelog_archive.md` 에 있다(1~11회차는 2026-12-09-event, 12~26회차는 2026-12-13-event, 27~39회차는 2026-12-16-event, 40~48회차는 2026-12-19-event, 49~52회차는 2026-12-21-event, 53회차는 2026-12-22-event, 54~55회차는 2026-12-23-event, 56회차는 2026-12-24-event, 57회차는 2026-12-26-event, 58회차는 2026-12-26-event-r2, 59회차는 2026-12-26-event-r3, 60회차는 2026-12-28-event 가 옮김, 내용 불변).

## 2026-12-28-event (61회차, 사건·증분 · T3 확인점 — Flight 16 Ship 43 회수 판정 · CI 실행)

**사건**: 두 번째 1급 보도를 찾았다. Reuters 12/22 기사는 Ship 이 궤도 비행 뒤 발사대 로봇 팔에 안겼다고 썼다 (출처: [Reuters 12/22 — Spokesman-Review 게재본](https://www.spokesman.com/stories/2026/dec/22/spacexs-starship-lands-in-texas-completing-first-f/)). LL2 재조회에서도 Ship 43 착륙은 성공이다 (출처: [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: Ship 43 회수 **인정** — 근거는 LL2 success 와 1급 보도 2곳(CNBC·Reuters)이다 (출처: `state.definitions.ship_recovery`). B-2027-1 Ship 회수 1 → 2회, 판정은 '진행' 그대로다. R2 는 11/15 에 소진돼 확률 입력이 없다. T3 의 잔여 몫이 닫혔다 — 다음 확인점은 4Q26 10-K(2027-02-초 추정)다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $155.15(12/24 반일장 종가) 그대로 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**예상 방법 정정**: Reuters 기사는 12/22 당일 게시였다. 12/23~26 회차의 '못 찾음'은 검색 경로 문제였다. 앞으로 1급 보도는 첫 회차에 제목 정확 일치 검색과 통신 회원사 게재본까지 본다 (출처: `state.triggers_next_12m` T3 prev_2026_12_28).

**미게시 회차**: 12/21 r2 의 몫(Flight 16 결과)을 이번 회차가 닫았다. 나머지 4건은 추가 채택 없음.

**보관**: 60회차 기록을 보관본으로 옮겼다.
