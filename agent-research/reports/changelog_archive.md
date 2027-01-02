# Changelog 보관본 — 1~69회차(2026-09 ~ 2027-01)

69회차(2027-01-02-event)는 2027-01-02-event-r2 회차가 `reports/changelog.md` 에서 옮겨 왔다(내용 불변). 68회차(2027-01)는 2027-01-02-event 회차가 `reports/changelog.md` 에서 옮겨 왔다(내용 불변). 67회차(2027-01-01-event)는 2027-01 월간 회차가 `reports/changelog.md` 에서 옮겨 왔다. 66회차(2026-12-31-event-r2)는 2027-01-01-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 65회차(2026-12-31-event)는 2026-12-31-event-r2 회차가 옮겼다. 64회차(2026-12-30-event)는 2026-12-31-event 회차가 옮겼다. 63회차(2026-12-29-event-r2)는 2026-12-30-event 회차가, 62회차(2026-12-29-event)는 2026-12-29-event-r2 회차가, 61회차(2026-12-28-event)는 2026-12-29-event 회차가, 60회차(2026-12-26-event-r3)는 2026-12-28-event 회차가 옮겼다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 관제실 데이터 예산(test_cockpit) — 변화 이력을 짧게 둔다. 69회차(2027-01-02-event) 이후는 `changelog.md` 에 남아 있었고, 지금 `changelog.md` 에는 70회차부터 남아 있다.

## 2027-01-02-event (69회차, 사건·증분 · 'FAA, Flight 16 두 단 캐치 허가' 보도 재울림 · CI 실행)

**사건**: 감시관이 잡은 보도는 2026-12-15 StockTwits 기사다. 49회차(12/16)가 기록한 FAA 면허 갱신의 재울림이다. Flight 16 은 12/21 에 비행을 마쳤다. LL2 재조회(갱신 12/23)로 두 단 회수 기록이 그대로임을 확인했다 (출처: [StockTwits 12/15](https://stocktwits.com/news-articles/markets/equity/spcx-stock-edges-higher-as-faa-clears-starship-flight-16-dual-catch-attempt-later-this-month/cN5y0x1Rabz) · [LL2 Flight 16](https://ll.thespacedevs.com/2.4.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: 변화 없음 — 확률 30/50/20 · 확률가중 $35 · 밴드 $35~$121 · 중심 $68 · 이정표 판정 그대로(달성 1 · 진행 23 · 미판정 4 · 미달 1). T3 에 메모 1줄만 달았다. Flight 17 은 LL2 NET 2027-01(월 단위) 그대로다 (출처: `state.triggers_next_12m` T3).

**가격**: $152.34(12/31) 그대로 — 1/1 휴장. EDGAR 최신은 12/30 Form 4 다 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/) · [EDGAR](https://data.sec.gov/submissions/CIK0001181412.json)).

**미게시 회차**: 5건 모두 추가 채택 없음. **보관**: 68회차 기록을 보관본으로 옮겼다.

## 2027-01 (68회차, 월간 정기 · PHASE 1~5 전체 · CI 실행)

**12월 결산**: 확률을 움직인 사건은 없다 — 30/50/20 그대로. 리스 체결(12/1, 가중평균 약 8.28%) · Tesla 결합 결렬(12/7) · Flight 16 두 단 회수 · 락업 해제(12/8) · Grok 소송 확대는 사전 확약 규칙의 조건 밖이다 (출처: [8-K 2.03](https://www.sec.gov/Archives/edgar/data/1181412/000162828026077444/spcx-20261201.htm) · [8-K 8.01](https://www.sec.gov/Archives/edgar/data/1181412/000162828026077534/spcx-20261207.htm) · [LL2 Flight 16](https://ll.thespacedevs.com/2.4.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**이정표**: B-2027-1 **진행 → 달성** — 첫 달성이다. 11/15 에 정한 읽기 규칙(판정 연도 첫 회차에 누적 충족이면 달성)대로 궤도 투입 3회 · Ship 회수 2회로 판정했다. 채점은 달성 1 · 진행 23 · 미판정 4 · 미달 1 이다 (출처: `state.definitions.count_milestone_early`).

**규칙 제안 심의**: ② 리스 금리 8% 초과 — **미채택**(조건을 본 뒤 채택하면 사후 조정 · 상쇄 칸 없음) → 앞으로의 조달만 세는 ②'(9% 초과) 신설(미채택). ① Tesla 합병 — **폐기**(결렬 공시).

**재산정**: 10년물 4.94% → 5.06%(2026-12-30, FRED) · 할인율 12.69% → 12.81% · 확률가중 35.75 → 35.38, **$36 → $35** · 밴드 $36~$121 → **$35~$121** · 중심 $68 그대로. 시나리오 숫자 불변, 약세 논거에서 'Tesla 합병 희석' 삭제 (산식: 0.30×75.8 + 0.50×24.0 + 0.20×3.27).

**가격**: 기준가 $152.34(12/31) — 12월호 $137.92 대비 +10.5% · AI 내재가치 $1,331십억 → $1,527십억 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**트리거**: T26 신설(CEO 보유분 락업 2027-06-12) · T3 에 Flight 17(LL2 NET 2027-01) 기록.

**미게시 회차**: 5건 모두 추가 채택 없음(몫은 52~67회차가 게시). **보관**: 67회차 기록을 보관본으로 옮겼다.

## 2027-01-01-event (67회차, 사건·증분 · CEO 의 'Anthropic 분쟁 해결' 게시 · CI 실행)

**사건**: CEO 는 12/30 X 에 Anthropic 과의 분쟁이 빠르게 해결됐고 며칠 만에 직원 접근을 되살렸다고 썼다(발언). Anthropic 은 Reuters 논평 요청에 답하지 않았다 (출처: [Reuters 12/31(Onmanorama 게재)](https://www.onmanorama.com/news/world/2026/12/31/musk-temporarily-blocks-anthropic-access.html)). 차단 주체를 두고 NYT 전언과 CEO 는 여전히 엇갈린다 (출처: [Investing.com 12/30](https://www.investing.com/news/stock-market-news/spacex-shares-fall-after-report-it-used-anthropics-ai-to-train-grok-5107571)).

**판단층**: 양사 EDGAR(2027-01-01 KST)에 약정 변경·해지 통지 공시가 없다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) — 최신 12/30 Form 4 · [EDGAR Anthropic](https://data.sec.gov/submissions/CIK0002130357.json) — 마지막 8-K 11/25). T14 '대기' 유지 · 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $151.00 → **$152.34**(12/31 종가, +0.89%) · 시가총액 $2,069십억 · AI 내재가치 $1,527십억 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**미게시 회차**: 5건 모두 추가 채택 없음(몫은 52~66회차가 게시).

**보관**: 66회차 기록을 보관본으로 옮겼다.

## 2026-12-31-event-r2 (66회차, 사건·증분 · CEO 두 번째 증여 Form 4 · CI 실행)

**사건**: CEO 가 12/29 Class A 4,112,128주를 증여했다(코드 G · 가격 $0 · 거래 후 신탁 827,979,542주 · 12/30 접수). 각주는 Trump Account(Invest America) 자선 증여다 (출처: [Form 4](https://www.sec.gov/Archives/edgar/data/1181412/000110465926141783/xslF345X06/tm2632913-1_4seq1.xml)). 12/18 의 1,000만 주와 합치면 14,112,128주다.

**판단층**: 기존 주식의 이전이라 주식수 135.81억주 그대로다. 회사 몫의 발행 공시는 없다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) 2026-12-31 KST — 최신이 이 Form 4). 재무부 보도자료 목록에도 두 번째 배분 발표가 없다 (출처: [재무부](https://home.treasury.gov/news/press-releases) 2026-12-31 KST). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $151.00(12/30) 그대로 · 12/30 거래량 94,520,477 로 사후 수정 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**미게시 회차**: 5건 모두 추가 채택 없음(몫은 52~65회차가 게시).

**보관**: 65회차 기록을 보관본으로 옮겼다.

## 2026-12-31-event (65회차, 사건·증분 · Claude 증류 보도와 AI 고객 B · CI 실행)

**사건**: NYT 12/30 이 현·전 직원 십수 명을 인용해 'SpaceX 엔지니어들이 1년 넘게 Claude 답을 Grok 학습에 썼다'고 보도했다. 접근은 1월과 11월에 끊겼고, 11월 뒤 Tesla 와 일부 SpaceX 직원은 복구, Grok 학습 팀은 영구 차단됐다 (출처: [IBTimes 12/30 — NYT 전언](https://www.ibtimes.com/spacex-used-anthropic-claude-train-grok-3811442) · [Gizmodo 12/30](https://gizmodo.com/elon-musks-spacex-secretly-used-claude-to-train-grok-report-2000859014) · [The Decoder 12/30](https://the-decoder.com/elon-musks-spacexsi-reportedly-trained-grok-on-claudes-answers/)). CEO 는 X 에 '끊은 것은 우리'이며 관계는 'very positive' 라고 썼다(발언 — 판단 근거 아님).

**판단층**: Anthropic 은 3Q 매출 34.5% 의 AI 고객 B 다 (출처: [SpaceX 10-Q 2026-09-30](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm)). 보도는 컴퓨트 약정의 해지·축소를 말하지 않는다. EDGAR 에 해지 통지 8-K 는 없다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) 2026-12-31 KST — 최신 12/23 Form 4). T14 '대기' 유지(메모) · T19 감시관 연결은 틀림(저작권 소송과 다른 사안). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $154.50 → $151.00(12/30 종가, −2.27%) · AI 내재가치 $1,556십억 → $1,509십억 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**미게시 회차**: 5건 모두 추가 채택 없음(몫은 52~64회차가 게시).

**보관**: 64회차 기록을 보관본으로 옮겼다.

## 2026-12-30-event (64회차, 사건·증분 · Nvidia 칩 할인 보도와 CEO 부인 · CI 실행)

**사건**: NYT 12/23 이 익명 출처를 인용해 'SpaceX 가 2027년 Nvidia 칩 약 $2,500억어치를 사들이고 할인·부품 우선 배정을 받는다'고 보도했다 (출처: [Forbes 12/23 — Yahoo 게재, NYT 전언](https://finance.yahoo.com/technology/ai/articles/spacexs-reported-250-billion-nvidia-153632335.html) · [The Next Web 12/23](https://thenextweb.com/news/nvidia-spacex-rebates-discounts-musk-huang-nyt)). CEO 는 X 에 'As far as I know, we're paying the same price as everyone else.'라고 답했다(발언 — 판단 근거 아님) (출처: [TipRanks 12/29](https://www.tipranks.com/news/elon-musk-says-spacex-pays-full-price-for-nvidia-chips-yet-a-10-48-billion-rebate-bill-tests-nvda-stock)).

**판단층**: $2,500억은 보도값이고 회사 공시가 아니다. 공시된 것은 10-Q 현금흐름표의 'Proceeds from product rebates' $1,372M(2026년 9개월, 공급사 미기재)뿐이다 (출처: [SpaceX 10-Q 2026-09-30](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/spcx-20260930.htm)). EDGAR 에 구매 약정 8-K 는 없다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) 2026-12-30 KST — 최신 12/23 Form 4). 규칙·이정표 입력 없음 · T1 에 확인점 메모(4Q26 10-K 구매 약정 주석). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $154.47 → $154.50(12/29 종가, +0.02%) (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**미게시 회차**: 5건 모두 추가 채택 없음(몫은 52~63회차가 게시).

**보관**: 63회차 기록을 보관본으로 옮겼다.

## 2026-12-29-event-r2 (63회차, 사건·증분 · Trump Account '2주' 보도 재울림 · CI 실행)

**사건**: '머스크, 더 많은 어린이에게 SpaceX 2주를 가능한 한 빨리' 보도는 같은 날 62회차가 다룬 CEO 12/26 X 게시의 재울림이다. 2주는 계좌마다 회사 1주와 CEO 1주다 (출처: [SpaceX IR 12/21](https://ir.spacex.com/updates/releases-details/2026/SpaceX-Shares-Now-in-the-Hands-of-9-2-Million-American-Children-2026-uB7Rhg_vGQ/default.aspx)). 발언이라 후보 표에만 둔다.

**판단층**: EDGAR 재조회에 발행 공시가 없다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) 2026-12-29 KST — 최신 12/23 Form 4). 재무부 보도자료 목록에도 12/22 뒤 두 번째 배분 발표가 없다 (출처: [재무부 보도자료](https://home.treasury.gov/news/press-releases) 2026-12-29 KST). 주식수 135.81억주 그대로. 규칙·이정표 입력 없음. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $154.47(12/28 종가) 그대로 · 12/28 거래량은 62,641,193 으로 사후 수정됐다 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**미게시 회차**: 5건 모두 추가 채택 없음(몫은 52~62회차가 게시).

**보관**: 62회차 기록을 보관본으로 옮겼다.

## 2026-12-29-event (62회차, 사건·증분 · Trump Account 추가 출연 보도 · CI 실행)

**사건**: CEO 가 주말 X 에 새로 청구된 Trump Account 에도 SpaceX 주식을 '가능한 한 빨리' 넣겠다고 썼다(발언 — 후보 표에만) (출처: [Primary 12/28 — Business Insider 12/27 전언](https://theprimary.com/business/2026-12-28/spacex-more-shares-trump-accounts)). 회사 IR 12/21 이 이미 '청구가 늘면 추가 출연'을 적었다 (출처: [SpaceX IR 12/21](https://ir.spacex.com/updates/releases-details/2026/SpaceX-Shares-Now-in-the-Hands-of-9-2-Million-American-Children-2026-uB7Rhg_vGQ/default.aspx)). 재무부 12/22: 청구 계좌 1,000만 개 초과 (출처: [재무부 12/22](https://content.govdelivery.com/accounts/USTREAS/bulletins/4376590)).

**판단층**: 회사 몫이 신주라도 12/17 뒤 청구분은 최소 약 80만 주(약 0.006%)다. 발행 공시가 없어 주식수 135.81억주 그대로다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) 2026-12-29 KST — 최신 12/23 Form 4). 규칙·이정표 입력 없음. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $155.15 → $154.47(12/28 종가, −0.44%) · 시가총액 $2,098십억 · AI 내재가치 $1,556십억 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**미게시 회차**: 12/18 사본의 몫(Trump Account 출연)의 후속을 1차 원천으로 이어받았다. 나머지 4건은 추가 채택 없음.

**보관**: 61회차 기록을 보관본으로 옮겼다.

## 2026-12-28-event (61회차, 사건·증분 · T3 확인점 — Flight 16 Ship 43 회수 판정 · CI 실행)

**사건**: 두 번째 1급 보도를 찾았다. Reuters 12/22 기사는 Ship 이 궤도 비행 뒤 발사대 로봇 팔에 안겼다고 썼다 (출처: [Reuters 12/22 — Spokesman-Review 게재본](https://www.spokesman.com/stories/2026/dec/22/spacexs-starship-lands-in-texas-completing-first-f/)). LL2 재조회에서도 Ship 43 착륙은 성공이다 (출처: [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: Ship 43 회수 **인정** — 근거는 LL2 success 와 1급 보도 2곳(CNBC·Reuters)이다 (출처: `state.definitions.ship_recovery`). B-2027-1 Ship 회수 1 → 2회, 판정은 '진행' 그대로다. R2 는 11/15 에 소진돼 확률 입력이 없다. T3 의 잔여 몫이 닫혔다 — 다음 확인점은 4Q26 10-K(2027-02-초 추정)다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $155.15(12/24 반일장 종가) 그대로 (출처: [stockanalysis](https://stockanalysis.com/stocks/spcx/history/)).

**예상 방법 정정**: Reuters 기사는 12/22 당일 게시였다. 12/23~26 회차의 '못 찾음'은 검색 경로 문제였다. 앞으로 1급 보도는 첫 회차에 제목 정확 일치 검색과 통신 회원사 게재본까지 본다 (출처: `state.triggers_next_12m` T3 prev_2026_12_28).

**미게시 회차**: 12/21 r2 의 몫(Flight 16 결과)을 이번 회차가 닫았다. 나머지 4건은 추가 채택 없음.

**보관**: 60회차 기록을 보관본으로 옮겼다.

## 2026-12-26-event-r3 (60회차, 사건·증분 · 우크라이나 제한 — 하원의원 조사 공언 보도 · CI 실행)

**사건**: Panetta 하원의원이 12/24 X 에 SpaceX 의 제한 인정을 두고 조사·증언을 촉구했다 (출처: [Interfax-Ukraine 12/24](https://interfax.com.ua/news/general/1257771.html)). Gallego 상원의원은 새 의회에서 소환장을 내겠다고 했다 (출처: [Fortune 12/24](https://fortune.com/2026/12/24/democrats-investigate-elon-musk-spacex-ukraine-starlink/)). 의원실 보도자료에는 이 건이 없다(최신 12/23) (출처: [Panetta 의원실](https://panetta.house.gov/media/press-releases)).

**판단층**: T7 '부분 확인' 유지 — 공언은 공식 응답·새 경로가 아니다. 확인점 2027-01-04 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $155.15(12/24 반일장 종가, 12/25 휴장) 그대로. 미게시 회차 5건은 추가 채택 없음.

**보관**: 59회차 기록을 보관본으로 옮겼다.

59회차(2026-12-26-event-r2)는 2026-12-26-event-r3 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 관제실 데이터 예산(test_cockpit) — 변화 이력을 짧게 둔다. 60회차(2026-12-26-event-r3) 이후는 `changelog.md` 에 남아 있다.

58회차(2026-12-26-event)는 2026-12-26-event-r2 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 관제실 데이터 예산(test_cockpit)에 미게시 회차가 거듭 막혔다 — 변화 이력을 짧게 둔다. 59회차(2026-12-26-event-r2) 이후는 `changelog.md` 에 남아 있다.

57회차(2026-12-24-event)는 2026-12-26-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 미게시 12/25 회차가 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다 — 관제실 데이터 예산 탓으로 추정한다. 58회차(2026-12-26-event) 이후는 `changelog.md` 에 남아 있다.

56회차(2026-12-23-event)는 2026-12-24-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 같은 id 의 앞선 2026-12-24-event 가 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다 — 관제실 데이터 예산 탓으로 추정한다.

## 2026-12-26-event-r2 (59회차, 사건·증분 · Tesla 합병 결렬 보도 재울림 · CI 실행)

**사건**: 'Tesla·SpaceX 합병 협상 중단' 보도는 12/7 결렬 기사의 재울림이다 (출처: [Star-Advertiser 12/7](https://www.staradvertiser.com/2026/12/07/breaking-news/tesla-spacex-suddenly-end-mega-merger-talks-over-valuation/)). EDGAR 재조회(2026-12-26 KST)에서 12/7 뒤 양사의 합병 8-K·S-4 는 없다 (출처: [EDGAR SpaceX](https://data.sec.gov/submissions/CIK0001181412.json) · [EDGAR Tesla](https://data.sec.gov/submissions/CIK0001318605.json)).

**판단층**: T6 '확인(결렬)' 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $155.15(12/24 반일장 종가, 12/25 휴장) 그대로. 미게시 회차 5건은 추가 채택 없음.

**보관**: 58회차 기록을 보관본으로 옮겼다.

## 2026-12-26-event (58회차, 사건·증분 · T22 Cochise County 이의 확인점 · 직원 사망 소송 이어받기 · CI 실행)

**사건**: Cochise County 데이터센터 승인에 이의가 들어왔다. 카운티 확인 4건이고, 환경 단체 4곳·주민의 이의는 12/23 접수다. 감독위원회는 접수 뒤 60일 안에 심리한다 (출처: [KVOA 12/24](https://www.kvoa.com/news/cochisecounty/spacex-data-center-in-cochise-co-faces-4-appeals/article_72c60368-43df-40c0-8b54-049374398cb5.html)).

**판단층**: T22 대기 → 부분 확인. 미게시 12/25 회차의 직원 사망 고용 소송 보도를 T25(대기)로 이어받았다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $155.15(12/24 반일장 종가) → 시가총액 $2,107십억 · AI 내재가치 $1,565십억.

**보관**: 이정표 판정 이력의 2026-12 월간 이전 줄을 status_history_archive 칸으로 옮겼다(값 불변). 57회차 기록을 보관본으로 옮겼다.

## 2026-12-24-event (57회차, 사건·증분 · President·COO Form 4 · 우크라이나 브리핑 이어받기 · CI 실행)

**사건**: President·COO 가 12/21 옵션 123,970주를 행사했고, 같은 수를 10b5-1 계획(6/23 채택)에 따라 팔았다. Class B 652,598주는 Class A 로 바꿔 증여했다. 각주는 7월 Trump Account 약정이라고 적는다 (출처: [Form 4](https://www.sec.gov/Archives/edgar/data/1181412/000110465926140710/xslF345X06/tm2632362-2_4seq1.xml)).

**판단층**: Class A 직접 보유는 거래 전후 2,472,035주로 같다. 내부자 거래를 조건으로 둔 규칙·이정표는 없다. 주식수는 135.81억주 그대로다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $154.91(12/23 종가) → 시가총액 $2,104십억 · AI 내재가치 $1,562십억.

**미게시 회차·보관**: 같은 id 의 앞선 실행이 다룬 회사 우크라이나 브리핑을 원문으로 다시 확인했다. 그 내용을 T7 에 적었다 — 분쟁 개입은 1건 그대로다. 56회차 기록을 보관본으로 옮겼다. 재무 표 산식 메모를 줄였다(원문은 화면 밖 칸에 그대로).

## 2026-12-23-event (56회차, 사건·증분 · Flight 16 Ship 43 캐치 · CI 실행)

**사건**: Ship 43 이 12/22 Starbase 발사탑 팔에 잡혔다. 발사 기록은 19:48 UTC 'Ship 43 has landed.' 를 적었다. 부스터는 12/21 에 잡혔다 (출처: [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/) · [CNBC 12/22](https://www.cnbc.com/2026/12/22/spacex-wraps-starship-test-flight-with-recovery-of-booster-and-rocket.html)).

**판단층**: Ship 회수 근거는 1/2(발사 기록 + CNBC)라 판정 대기다. B-2027-1 은 '진행' 그대로다. T3 확인점은 12/28(KST)이다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 판정 **변화 없음**. 기준가 $150.35(12/22 종가) → 시가총액 $2,042십억 · AI 내재가치 $1,500십억.

**미게시 회차·보관**: 12/22 r2 의 T23 피고 표기를 Reuters 게재본으로 채택했다. 54·55회차 기록을 보관본으로 옮겼다. 화면 트리거 칸 23곳(확인 방법 10 · 예상 방법 교정 6 · 예상일 7)을 줄였다(원문은 화면 밖 칸에 그대로).

54·55회차(2026-12-21-event · 2026-12-22-event)는 2026-12-23-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 2026-12-22-event-r2 와 같은 id 의 앞선 2026-12-23-event 가 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다 — 관제실 데이터 예산 탓으로 추정한다. 56회차(2026-12-23-event) 이후는 `changelog.md` 에 남아 있다.

53회차(2026-12-19-event-r2)는 2026-12-22-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 2026-12-21-event-r2 가 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다 — 54회차 관제실 데이터가 이미 예산 경계에 붙어 있었던 탓으로 추정한다.

## 2026-12-22-event (55회차, 사건·증분 · CEO 증여 Form 4 · 회사 Trump Account 배분 · Flight 16 발사·부스터 포획 · CI 실행)

**사건**: CEO 가 12/18 SpaceX Class A 10,000,000주를 증여했다(Form 4 코드 G · 가격 $0 · 거래 후 신탁 보유 832,091,670주). 각주는 Trump Account 증여를 위한 자선 증여라고 적는다. 회사는 12/21 IR 에서 920만 계좌마다 회사 1주와 CEO 1주를 넣었다고 밝혔다. Flight 16 은 12/21 21:13 UTC 에 발사됐다. 부스터 23 은 발사탑에 잡혔고 위성 배치도 끝났다. Ship 43 결과는 아직 없다 (출처: [Form 4](https://www.sec.gov/Archives/edgar/data/1181412/000110465926139807/xslF345X06/tm2632362-1_4seq1.xml) · [SpaceX IR 12/21](https://ir.spacex.com/updates/releases-details/2026/SpaceX-Shares-Now-in-the-Hands-of-9-2-Million-American-Children-2026-uB7Rhg_vGQ/default.aspx) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: 증여는 기존 주식의 이전이라 주식수 135.81억주는 그대로다. 회사 몫이 신주라도 약 920만주(약 0.07%)이고, 발행 공시는 아직 없다. B-2027-1 궤도 투입은 2회에서 3회가 됐다. 2026 비행 참고값은 4회에서 5회가 됐다. T3 확인점 12/24(KST) 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 판정 **변화 없음**. 기준가 $154.00 → $151.77(12/21 종가, −1.45%) → 시가총액 $2,061십억 · 중심 대비 −55% · AI 내재가치 $1,519십억.

**미게시 회차·보관**: 12/21 r2 사본의 취소 원인(지상 추진제 계통 누출)을 CNBC 원문으로 채택했다. 같은 id 의 앞선 12/22 실행은 verify_list 에 kpi_history 8칸이 빠져 막혔다. 이번에는 8칸을 올렸다. 관제실 데이터 예산에 대비해 53회차 기록을 보관본으로 옮겼다. 화면에 실리는 긴 칸 10곳도 줄였다(원문은 화면 밖 칸에 그대로).

## 2026-12-21-event (54회차, 사건·증분 · GPU 조달 금리 보도 재울림 · Flight 16 취소·재지정 · 미게시 12/20 BEAD 이어받기 · CI 실행)

**사건**: Motley Fool 12/19 '$320억 신규 부채의 비싼 조건' 보도는 12/5 회차가 8-K 로 확정한 GPU 리스 조달(T5)의 재울림이다. 새로 대조한 1차 원천은 10-Q 부채 주석이다. 6월 무담보채는 원금 $25,000M · 가중 5.855% 이고, 9/30 공정가치는 $22,932M(장부 $24,855M)이다. Flight 16 은 12/20 지상 장비 문제로 T-20분에 멈춘 뒤 취소됐고, NET 12/21 21:00 UTC 로 다시 잡혔다. 게시되지 못한 12/20 회차의 BEAD 무보조 모델 계약도 NTIA 원문으로 다시 확인했다 (출처: [Motley Fool 12/19](https://www.fool.com/investing/2026/12/19/spacex-32-billion-in-new-debt-comes-with-a-costly-surprise/) · [10-Q 부채 주석](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/R18.htm) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/) · [NTIA 11/23](https://broadbandusa.ntia.gov/waivers-policies/BEAD_Model_Zero_Outlay_Agreement)).

**판단층**: 유통 수익률(보도 7.5~8.5%)은 새 발행 금리가 아니다. 제안 ②는 '조건 충족·미채택' 그대로이고 다음 월간 회차가 심의한다. T3 확인점 12/23 → 12/24(KST). T24(BEAD 무보조 계약) 신설(대기). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $154.00(12/18 종가 — 그 뒤 주말) · 중심 대비 −56%. 12/18 거래량은 383,641,749 로 사후 수정됐다(종가 불변).

**미게시 회차·보관**: 12/20 사본의 BEAD 사실 중 NTIA 원문과 상원 서한 보도만 채택했다. 서한 원문과 회사 답신은 다시 열지 못해 싣지 않았다. 관제실 데이터 예산에 대비해 49~52회차 기록을 `changelog_archive.md` 로 옮겼다. 화면에 실리는 긴 트리거 칸 4곳도 줄였다(원문은 detail 칸에 그대로).

## 2026-12-19-event-r2 (53회차, 사건·증분 · CEO '매월 추가 출연' 발언 · Flight 16 일정 재울림 · CI 실행)

**사건**: CEO 가 12/17 X 에 'SpaceX 와 내가 계좌가 활성화되는 대로 매월 추가 주식을 출연한다'고 적었다(Yahoo Finance 12/18 인용 — 발언, 판단 근거 아님). 회사 몫은 신주인데 발행 공시는 아직 없다. EDGAR 최신 공시는 여전히 12/11 Form 4 다. Flight 16 목표 보도는 12/16 회차가 기록한 일정의 재울림이다. LL2 는 'Go for Launch' · NET 12/20 21:00 UTC · 두 단 모두 캐치 시도 그대로다 (출처: [Yahoo Finance 12/18](https://finance.yahoo.com/markets/stocks/articles/musk-spacex-donate-incremental-shares-173657525.html) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: 발언은 후보 표에만 올렸다. 감시관의 T2 연결은 틀렸다(12/8 해제 물량이 아니다). 주식수 135.81억주 그대로. T3 확인점 12/23 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $152.41 → $154.00(12/18 종가, +1.04%) → 시가총액 $2,091십억 · 중심 대비 −56% · AI 내재가치 $1,549십억. 12/18 거래량 383,840,493 은 해제 전 20일 평균의 약 4.26배다. 면제 효력일·만기일이 겹쳐 귀속하지 않는다.

**미게시 회차**: 12/18 사본의 락업 면제 후속(CEO 발언·효력일 가격)을 채택했다. 나머지 4회차는 추가 채택이 없다.

49~52회차(2026-12-16-event ~ 2026-12-19-event)는 2026-12-21-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 2026-12-20-event 가 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다 — 관제실 데이터 예산의 보장 단계가 바닥까지 덜고도 넘친 경로로 추정한다. 53회차(2026-12-19-event-r2) 이후는 `changelog.md` 에 남아 있다.

40~48회차(2026-12-09-event ~ 2026-12-15-event-r2)는 2026-12-19-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 2026-12-17-event-r2 와 2026-12-18-event 가 관문에 막혀 게시되지 못했다(사유는 작성 환경에서 확인하지 못함). 앞선 미게시 회차들의 원인이 관제실 데이터 예산(test_cockpit)이었으므로 같은 원인에 대비한다.

## 2026-12-19-event (52회차, 사건·증분 · FCC 위성 시장 접근 상호주의 제안 채택 · 미게시 12/18 이어받기 · CI 실행)

**사건**: FCC 가 12/17 공개회의에서 위성 시장 접근 상호주의 NPRM(GN Docket 26-48)을 채택했다(보도: FCC 26-89, 3명 전원 찬성). 채택본은 아직 게시 전이고, 11/24 초안은 상호주의 추정의 유지·폐지·수정과 '같은 제약을 거는' 방안에 의견을 묻는다. 나라 이름은 주로 EU·캐나다이고 중국·인도는 USTR 지적으로 한 번 나온다. Starlink 의 인도 상용 개시는 미승인이다 — 상용 주파수 배정이 보류돼 있고 12/17 시험 주파수를 신청했다(PTI). 게시되지 못한 12/18 회차의 두 사건도 원문으로 다시 확인했다: CEO 락업 일부 면제(Trump Account 출연, 12/18 효력)와 Grok 부당 사망 소송(텍사스 북부 연방지법). EDGAR 최신 공시는 여전히 12/11 Form 4 다 (출처: [연방관보 91 FR 83024](https://thefederalregister.org/documents/2026-25605/sunshine-act-meetings-open-commission-meeting-thursday-december-17-2026) · [GSM Global News 12/17](https://gsmglobalnews.com/article/d20261217-rt1325-fccsat1.html) · [FCC 초안 DOC-427537A1](https://docs.fcc.gov/public/attachments/DOC-427537A1.txt) · [Business Today 12/17](https://www.businesstoday.in/technology/news/story/starlink-moves-closer-to-india-launch-seeks-spectrum-to-test-locally-made-satellite-terminals-report-573886-2026-12-17) · [SpaceX 보도자료 12/16](https://www.prnewswire.com/news-releases/spacex-announces-lock-up-waiver-for-elon-musks-contribution-of-class-a-shares-to-trump-accounts-302970153.html) · [CNBC 12/17](https://www.cnbc.com/2026/12/17/musk-spacexsi-gambling-suicide-lawsuit.html)).

**판단층**: T20 '대기' → **'부분 확인'**(다음 확인점 채택본·의견 마감일, 2027-01-08 추정). 제안은 규칙이 아니라 입력이 없다. T2 에 락업 면제를 기록했다(대기, 판정 1/9). T23(Grok 대화 출력 피해 소송) 신설. 주식수 135.81억주 그대로. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $147.21 → $152.41(12/17 종가, +3.53%) → 시가총액 $2,070십억 · 중심 대비 −55% · AI 내재가치 $1,528십억.

**미게시 회차·보관**: 12/18 의 두 사건을 채택했고 12/17 r2·12/12 의 확인점(T20)을 닫았다. 관제실 데이터 예산에 대비해 40~48회차 기록을 `changelog_archive.md` 로 옮겼다.

## 2026-12-17-event (51회차, 사건·증분 · 4개 주 법무장관의 프론티어 AI 소송 · CI 실행)

**사건**: 로드아일랜드·켄터키·뉴멕시코·뉴햄프셔 법무장관이 12/16 로드아일랜드 연방지법에 Anthropic·OpenAI·Meta·Google·SpaceX 와 중국 AI 4개사를 제소했다. 청구 근거는 공공 방해·과실·이상 위험 활동·COPPA 위반이다. 소장과 함께 예비금지명령(독립 검증 전 고위험 모델 학습·공개 중지)을 신청했고, 금전 벌칙은 청구하지 않았다. 사건번호·심리 일정은 미확인이다. 재무부는 12/14 Shotwell 부부가 기증한 기존 SpaceX 주식의 첫 입금(약 200만 계좌)을 발표했다. EDGAR 최신 공시는 여전히 12/11 Form 4 다 (출처: [CNBC 12/16](https://www.cnbc.com/2026/12/16/four-states-sue-anthropic-openai-meta-spacex-over-safety-concerns.html) · [UPI 12/16](https://www.upi.com/Top_News/US/2026/12/16/4-state-attorneys-general-sue-ai-companies/4111797445362) · [미 재무부 12/14](https://content.govdelivery.com/accounts/USTREAS/bulletins/436461b)).

**판단층**: 법원 판단 전이라 입력이 없다. T16 을 주 법무장관 소송까지 넓혔다(대기). 감시관의 T14 연결은 틀렸다. 주식수 135.81억주는 그대로다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $147.21(12/16 종가, −1.37%) · 중심 대비 −54%. 12/15 거래량은 105,890,738 로 사후 수정됐다(종가 불변).

**미게시 회차**: 11/27 사본의 Trump Account 몫은 재무부 발표로 후속을 확인했다. 나머지 4회차는 추가 채택이 없다.

## 2026-12-16-event-r2 (50회차, 사건·증분 · Starbase Massey 시험장 화재 · CI 실행)

**사건**: 12/15(화, 현지) 저녁 Starbase Massey 시험장에서 화재가 났다. SpaceX 는 X 에 '작은 화재'였고 기체·시험과 관련이 없으며, 다친 사람과 대중 위험이 없었다고 밝혔다(보도 2곳 인용 — x.com 원문 미열람). Starbase·Brownsville 소방대가 껐다. 극저온 시험 중이던 Ship 45 는 시험대에 남아 있고, 원인은 발표되지 않았다. Flight 16(Ship 43)은 LL2 상 12/20 21:00 UTC 'Go for Launch' 그대로다. 마지막 갱신은 화재 전이다. EDGAR 최신 공시는 여전히 12/11 Form 4 다 (출처: [Starlust](https://starlust.org/fire-at-spacexs-starbase-no-injuries-or-damage-to-ship-45-reported/) · [MAMUL.am 12/16](https://mamul.am/en/news/379157) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: 지상 시험장 사고이고 Flight 16 기체가 아니다. B 축·확률 규칙 입력이 없어 T3 에 배경 메모만 남겼다(확인점 12/23 유지). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $149.25(12/15 종가 — 12/16 정규장 전) · 중심 대비 −54%. 12/15 거래량은 105,891,093 으로 사후 수정됐다(종가 불변).

**미게시 회차**: 5회차 모두 추가 채택이 없다. 사본에 화재 사실이 없다.

## 2026-12-16-event (49회차, 사건·증분 · 시리아 Starlink 면허 · Starship Flight 16 일정 · CI 실행)

**사건**: 시리아 통신·우편 규제청이 12/15 SpaceX 에 Starlink 전국 면허를 줬다. 범위는 영토·영해·영공이고 조건은 신원 확인·아랍어 요금 게시·기존 사용자 등록 등이다. 개시일·기간·요금은 없다. Flight 16 은 LL2 상 12/20 21:00 UTC 'Go for Launch' 이고 두 단 모두 캐치를 시도한다. FAA 면허 갱신은 보도로만 확인했다 (출처: [SANA 12/15](https://sana.sy/en/syria/2368649/) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: 시리아는 E-2028-1·A-2030-1 대상 밖이라 입력이 없다. T3 확인점을 Flight 16 결과(12/23 KST)로 옮겼다. T12 확인점(12/16)에도 시 회의록 승인본은 아직 없다 — '부분 확인' 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $149.25(12/15 종가, +1.57%) · 중심 대비 −54%.

**미게시 회차·보관**: 같은 날 앞선 실행의 협정 조건은 PDF 를 읽지 못해 채택하지 않았다. 27~39회차 기록을 `changelog_archive.md` 로 옮겼다.

## 2026-12-15-event-r2 (48회차, 사건·증분 · 애리조나 데이터센터 보도 재울림 · CI 실행)

**사건**: 새 사실 없음. 47회차가 처리한 IBTimes UK 12/14 헤드라인(T22)이 다시 울렸다. 새로 연 KNAU 12/14 는 KJZZ 12/13 과 같은 통신 기사의 재게재다. 새 내용은 법무장관 발언(전력 사용이 APS 주 전체 출력의 3분의 2)뿐이고 판단 근거로 쓰지 않는다. 주민 이의 접수·감독위원회 심리 일정 보도는 없다(마감 12/24 17시). 감독위원회가 11/26 법무장관실 상대 공공기록 소송을 승인했다는 보도는 인허가 절차가 아니라 배경으로만 적었다. EDGAR 최신 공시는 여전히 12/11 Form 4 다 (출처: [KNAU 12/14](https://www.knau.org/knau-and-arizona-news/2026-12-14/mayes-spacex-data-center-proposal-should-be-rejected-after-company-obscured-its-identity) · [Herald/Review 11/26](https://www.myheraldreview.com/news/cochise_county/cochise-county-authorizes-litigation-against-mayes-pushes-back-on-spacex-delay/article_9cb7c27c-aa75-40c9-ab27-76c95361ef26.html) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T22 '대기' · 예상일 12/26 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $146.95(12/14 종가) 유지 — 12/15 정규장 전이다. 12/14 거래량은 109,380,244 로 사후 수정됐다(종가 불변).

**미게시 회차**: 5회차 모두 추가 채택이 없다. 사본에 애리조나 데이터센터 사실이 없다.

## 2026-12-15-event (47회차, 사건·증분 · Grok 이미지 생성 피해 소송 연방 병합(MDL 3205) · 애리조나 이의 마감 확인 · CI 실행)

**사건**: JPML 이 12/14 Grok 이미지 생성 피해 개인 소송들을 MDL 3205 로 묶어 아칸소 서부 연방지법 Brooks 판사에게 배정했다. 피고는 SpaceXAI Corp. · SpaceX Super Intelligence LLC · SpaceXAI Holdings LLC 다. SpaceX 도 병합을 지지했다. 묶인 소송 수는 Reuters 20건, 10/2 신청 26건으로 갈린다. 주 법무장관 소송은 병합 밖이다. 10-Q 주석 16 은 10/2 병합 신청을 이미 공시했고, 이 소송들의 손실 범위를 추정할 수 없다고 적었다. Cochise County 승인은 특별사용 승인(SU26-22)이고 이의 마감은 12/24 17시다. 이의는 아직 접수되지 않았다. EDGAR 는 12/11 Form 4 뒤 새 공시가 없다 (출처: [Potts Law Firm 보도자료 12/14](https://www.prnewswire.com/news-releases/federal-panel-of-judges-centralizes-nationwide-grok-ai-sexual-exploitation-lawsuits-in-arkansas-following-potts-law-firms-motion-302966900.html) · [Reuters 12/14(wpnews 전재)](https://wpnews.pro/news/musks-spacex-faces-mass-litigation-over-ai-generated-child-sexual-abuse-images) · [10-Q R25](https://www.sec.gov/Archives/edgar/data/1181412/000162828026066880/R25.htm) · [ADI 12/11](https://arizonadailyindependent.com/2026/12/11/cochise-county-approves-special-use-permit-for-spacexs-50-billion-supercomputing-campus) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T18 을 주 법무장관 소송 + 개인 소송 MDL 로 넓혔다(대기). 공시된 절차의 진행이라 확률 규칙과 시나리오 입력이 없다. 주석이 공시한 병합 신청을 확인점으로 두지 않았던 것을 예상 방법에서 고쳤다. T22 예상일 12/26 은 그대로이고, 근거가 추정에서 보도 2곳 일치로 바뀌었다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $144.76 → $146.95(12/14 종가, +1.51%) → 시가총액 $1,996십억 · 중심 대비 −54% · AI 내재가치 $1,454십억. T2 판정 자: 12/14 거래량은 해제 전 20일 평균의 약 1.21배다.

**미게시 회차**: 5회차 모두 추가 채택이 없다. 사본에 이번 두 사건의 사실이 없다.

## 2026-12-14-event (46회차, 사건·증분 · 애리조나 Cochise County 데이터센터 승인과 법무장관 거부 촉구 · CI 실행)

**사건**: Cochise County 계획·구역위원회가 12/9 SpaceX 데이터센터 캠퍼스(Colossus 3)의 신청을 7-2 로 승인했다. 신청인 Tombstone Resources LLC 는 SpaceX 완전 자회사다. 신청 서류상 전력은 6GW, 사업비는 $500억이다. 신청 면적은 약 747에이커에서 1,300에이커 넘게 늘었다. 주 법무장관 Mayes 는 12/13 SpaceX 가 관여를 늦게 밝혔다며 거부를 촉구했다. 위법은 주장하지 않았고 소송도 내지 않았다. 감독위원회는 12/1 그의 연기 요청을 만장일치로 거부했다. 전력 계약은 협상 중이고 체결 보도는 없다. EDGAR 에 관련 공시는 없다 (출처: [KJZZ 12/13](https://www.kjzz.org/politics/2026-12-13/mayes-says-elon-musks-secretive-involvement-is-cause-to-reject-massive-cochise-county-data-center) · [AZFamily 12/10](https://www.azfamily.com/2026/12/10/cochise-county-commission-votes-7-2-advance-50b-spacex-data-center-project/) · [KTAR 12/3](https://ktar.com/arizona-technology-news/kris-mayes-spacex-cochise-county-nuisance-law) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T22(Cochise County 데이터센터 캠퍼스 — 감독위원회 이의 · 전력 계약 · 주 조치 · 공시 · 컴퓨트 GW) 신설, 대기. 6GW 는 전력 수요라 C-2027-1 입력이 아니다. 11/14 회차가 '월간에서 다룬다'고 미룬 사건을 12월 월간이 놓쳤다. 그래서 미룬 사건은 그 자리에서 트리거로 걸도록 예상 방법을 고쳤다. Skyhorse 헤드라인은 T19 재울림이고 새 원천은 없다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $144.76(12/11 종가) 그대로다 — 그 뒤 정규장이 없었다.

**미게시 회차**: 5회차 모두 추가 채택이 없다. 사본에 애리조나 데이터센터 사실이 없다.

## 2026-12-13-event (45회차, 사건·증분 · 국방부 AVO 시제 경쟁 공동 우승 · Skyhorse 의 Grok 학습 저작권 소송 · CI 실행)

**사건**: 국방부가 12/11 '자율 무인체 지휘(AVO)' 상금 경쟁의 우승사로 Anduril·Palantir·SpaceX 를 발표했다. 응모는 200건 초과, 평가자는 30명 초과였고, 우승사는 시제 개발을 이어 갈 계약을 받는다. 금액은 공개되지 않았다(1월 공고 상금 총액 최대 $1억). 헤드라인의 'SpaceX 선정'은 3사 공동 우승이다. 같은 날 Skyhorse Publishing 이 캘리포니아 북부 연방지법에 SpaceXSI 를 Grok 학습 저작권 침해로 제소했다(금액 미특정). EDGAR 는 12/7 8-K 8.01 뒤 12/11 CFO Form 4(증여)뿐이다 (출처: [국방부 Release 4674249 — DroneXL 전재](https://dronexl.co/2026/12/12/pentagon-avo-challenge-winners-anduril-palantir-spacex/) · [DIU 공고 1/13](https://www.diu.mil/latest/diu-and-dawg-launch-autonomous-vehicle-orchestrator-prize-challenge) · [Wisevoter 12/11](https://wisevoter.com/world/us/2026/12/11/skyhorse-publishing-sues-spacex-grok-training) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T21(국방부 AVO 시제 — 계약 공고 금액·생산 전환·10-K 서술) 신설, 대기. E-2027-4 는 2027 이정표이고 시제 계약은 2026년·금액 미공개라 입력 아님. T19 를 'Grok 학습 저작권 소송(NYT · Skyhorse)' 묶음으로 넓혔다(대기). 놓친 동종 소송(Chicken Soup 3/17, xAI 포함 8개사)을 기록했다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $139.22 → $144.76(12/11 종가, +3.98%) → 시가총액 $1,966십억 · 중심 대비 −53% · AI 내재가치 $1,424십억. T2 판정 자: 12/11 거래량은 해제 전 20일 평균의 약 2.45배(판정은 1/9).

**미게시 회차**: 12/12 사본의 Skyhorse 사실과 12/08 r2 사본의 '10-Q 주석 16 저작권 사건' 판단을 원문으로 다시 열어 채택했다. 11/23·11/27·12/04 는 추가 채택이 없다. 12/12 의 관문 실패 사유는 확인하지 못했다. 관제실 데이터 예산 재발에 대비해 12~26회차 기록을 `changelog_archive.md` 로 옮겼다.

## 2026-12-11-event-r2 (44회차, 사건·증분 · Amazon Leo·Relativity Terran R 발사 계약 · CI 실행)

**사건**: Amazon 이 12/10 Relativity Space 의 Terran R 발사를 확정 28회, 최대 70회 이상 확보했다고 발표했다. 첫 Leo 임무는 2028년이고 금액은 발표되지 않았다. Relativity 는 플로리다에 두 번째 공장·시험장·발사대를 짓는다(초기 확장 $565M — Florida Today 보도). Amazon 의 기존 발사 계약은 200회를 넘고, 궤도 위성은 400기를 넘는다. 초기 서비스는 여전히 'in the coming weeks'다. EDGAR 최신 공시는 12/7 8-K 8.01 그대로다 (출처: [Amazon 뉴스룸 12/10](https://www.aboutamazon.com/news/amazon-leo/amazon-leo-relativity-space-terran-r-launches) · [Florida Today 12/10](https://finance.yahoo.com/technology/articles/relativity-space-launch-70-amazon-150109571.html) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T4 '대기' 유지 — 요금·지역 게시가 아니라 발사 용량 확보다(`detail_note` 2026-12-11 r2). R5 입력 없음, T13 입력 아님. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $137.98(12/9) → $139.22(12/10 종가) → 시가총액 $1,891십억 · 중심 대비 −51% · AI 내재가치 $1,349십억. T2 판정 자: 12/10 거래량은 해제 전 20일 평균의 약 1.03배. 미게시 11/27·12/04·12/08 r2 사본의 Amazon·경쟁 발사 계열 후속을 같은 원문으로 채택했다.

## 2026-12-11-event (43회차, 사건·증분 · T12 Starbase 시 위원회 의결 확인점 · CI 실행)

**사건**: Starbase 시 위원회가 12/9 SpaceX 의 가스 발전소·슈퍼컴퓨트 시설(약 444에이커, 초기 단계 추정 자본투자 약 $240억)에 대해 재산세 감면 협정과 경제개발 협정을 승인했다. SpaceX 는 2030-12-31 까지 최소 $50억 투자와 상시 고용 100명 이상을 약속했다. 시는 2051년까지 고정 금액으로 26회, 합계 5억 5,600만 달러 넘게 받는다. 감면 비율·기간과 위원별 표결은 공개되지 않았다. 12/9 회의록은 12/14 특별회의 의제에 올랐다. TCEQ 허가 원문·SpaceX 공시·컴퓨트 GW 공식 수치는 없다(EDGAR 최신은 12/7 8-K 8.01) (출처: [Starbase 시 보도자료 12/9](https://cdn.prod.website-files.com/67fcab04e05680343de9ea4e/6b1a07d39fbc16232809e801_6b19caf9f4c4a7acc8b0e94b_Press%2520Release%2520-%2520SpaceX%2520Agreements%2520and%2520Intent%2520to%2520Eliminate%2520Property%2520Taxes%2520(12.09.26).pdf) · [12/14 특별회의 의제](https://cdn.prod.website-files.com/67fcab04e05680343de9ea4e/6b188d8511c54f240ff3e333_City_Commission_Special_Meeting_Agenda_2026-12-14.pdf) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T12 '대기' → **'부분 확인'**(① 확인, ②~⑤ 미확인 · 다음 확인점은 12/16 KST 회의록). 예상일 12/11 은 맞았다. 투자 약속·발전 설비는 컴퓨트 GW 가 아니라서 C-2027-1 입력이 없다. T2 판정 자 ① 정정 — 12/9 거래량이 119,593,005 로 사후 수정됐다(약 1.33배). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $137.98(12/9 종가 — 12/10 행은 장중 값) 그대로. 미게시 5회차가 모두 다음 확인점으로 적어 둔 'T12 12/9 의결'을 시 원문으로 채택했다.

## 2026-12-10-event (42회차, 사건·증분 · SDA-5 발사 주문 · Starship 플로리다 일정 보도 · CI 실행)

**사건**: 우주군 SSC 가 12/7 발표했다 — 11/30 NSSL Phase 3 Lane 1 임무 SDA-5 를 SpaceX 에 총액 $93M 로 배정했다. Falcon 9 로 Cape Canaveral 에서 FY2028 1분기에 쏘며, 화물은 Rocket Lab 이 만든 Tranche 2 Transport Layer 위성 여러 기다(기수 미공개). Starship 플로리다 첫 발사 '다음 달'은 CEO 발언 보도다(WESH 12/7). FAA 면허·날짜 공지는 없고, LL2 의 다음 Starship 은 Starbase 의 Flight 16(월 단위 12월, 미정)이다. EDGAR 최신 공시는 여전히 12/7 8-K 8.01 이다 (출처: [SSC 보도자료 12/7 — 전재본](https://www.satelliteevolution.com/post/space-force-awards-task-orders-to-launch-space-vehicles-for-high-volume-data-connectivity) · [WESH 12/7](https://www.wesh.com/article/spacex-starship-booster-prepares-for-move-to-florida/74633262) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T13 '대기' 유지 — ④ NSSL 배정의 입력은 'SpaceX 몫 유지'다(`note_2026_12_10`). T2 판정 자 ① 기록 — 12/9 거래량 118,888,170 은 해제 전 20일 평균의 약 1.32배다(`note_2026_12_10`, 판정은 1/9). E-2027-1 측정값 불변. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $137.98(12/9 종가) → 시가총액 $1,874십억 · 중심 대비 −51% · AI 내재가치 $1,332십억. 12/8 거래량은 80,361,702 로 사후 수정됐다. 미게시 5회차에서 추가로 채택한 것은 없다.

## 2026-12-09-event-r2 (41회차, 사건·증분 · NYT 저작권 소송 재울림 · CI 실행)

**사건**: 앞선 40회차가 처리한 NYT 소송의 재울림이다. 새로 확인한 것은 Fox 12/8 보도다 — 청구는 Grok 의 LLM 학습과 검색 증강 생성(RAG) 양쪽을 겨냥하고, SpaceX 는 즉답하지 않았다. 영구 금지명령·모델 폐기 청구는 집계 매체(Particle)에만 있다. DMCA 청구는 원천에서 확인되지 않았다. 사건번호 표기가 상충한다(Bloomberg 게재본 26-cv-15533 · stockanalysis 5:26-cv-15533). EDGAR 에 소송 8-K 는 없다 (출처: [Fox News 12/8](https://www.foxnews.com/media/new-york-times-sues-elon-musk-spacex-accuses-ai-chatbot-grok-copyright-infringement) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: T19 '대기' 유지(`note_2026_12_09_r2`). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $135.13(12/8 종가, 12/9 정규장 전) 그대로. 12/8 거래량 재조회값 80,375,000 은 잠정값으로 보고 기록에 반영하지 않았다. 미게시 5회차에서 추가로 채택한 것은 없다.

## 2026-12-09-event (40회차, 사건·증분 · NYT 저작권 소송 · FCC 상호주의 NPRM · 하원 NDA 서한 · CI 실행)

**사건**: NYT 가 12/7 샌프란시스코 연방법원에 SpaceX Super Intelligence LLC 를 Grok 저작권 침해로 제소했다(26-cv-15533). 청구는 '수십억 달러'로 금액이 특정되지 않았다. FCC 는 12/17 회의에 위성 시장 접근 상호주의 NPRM(GN Docket 26-48)을 올렸다. 하원 법사위 민주당 Raskin 은 Memphis·Southaven 데이터센터 NDA 자료를 요구했다. Blue Origin 은 첫 외부 조달로 $100억 넘게 모았다(평가 $1,400억). 소송 8-K 는 없다 (출처: [Reuters 12/7](https://www.investing.com/news/stock-market-news/new-york-times-sues-musksspacexsi-for-copyright-infringement-over-ai-training-5072553)).

**판단층**: T19(NYT 소송)·T20(FCC 12/17 표결) 신설. T10·T12·T13 기록만, 상태 불변. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $135.13(12/8 종가) → 시가총액 $1,835십억 · 중심 대비 −50%.

**보관**: 관제실 데이터 예산 때문에 12/08 r2·12/09 앞선 실행이 게시되지 못했다. 그래서 1~11회차 기록을 `changelog_archive.md` 로 옮겼다.

27~39회차(2026-12-01-event ~ 2026-12-08-event, 12월 월간 포함)는 2026-12-16-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 같은 날 앞선 12/16 실행이 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다 — 관제실 데이터 덩어리가 변화 이력 전체를 싣는다. 40회차(2026-12-09-event) 이후는 `changelog.md` 에 남아 있다.

## 2026-12-08-event (39회차, 사건·증분 · T2 180일 락업 만기 확인점 · CI 실행)

**사건**: 측정층이 T2 예상일 '2026-12-08 ~ 2027-01-07' 을 시작일로 읽고 12/8 00:00 KST 에 엔진을 깨웠다. 미국 시각으로는 12/7 장중이다. 424B4 해제 표에 따르면 12/8 물량은 최대 7억 9,760만주(135.81억주의 5.87%)다. 약정 문장은 제한이 '180일째 거래일 마감 직후'에 풀린다고 적으므로, 해제분이 정규장에서 처음 거래될 수 있는 날은 12/9(미국)다. EDGAR 에는 12/7 8-K 8.01 뒤 새 공시가 없고, 조기 해제·면제 8-K 도 없다. 마지막 Form 144 는 9/22 다 (출처: [424B4](https://www.sec.gov/Archives/edgar/data/1181412/000162828026042639/spaceexplorationtechnologi.htm) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $132.01(12/4)은 그대로다(12/7 행은 장중 값). 12/4 거래량은 71,974,552 로 사후 수정됐다. 해제 전 20일 평균 거래량은 90,196,860주(stockanalysis)이고, 해제 물량은 그 약 8.8일 치다.

**트리거·규칙**: T2 는 '대기'를 유지한다(판정할 거래 0일). 판정 자를 check 칸에 고정했다 — 12/9 거래량, 30일 일평균 거래량 vs 20일 평균, 창 끝 종가 vs 12/8 종가다. 예상일은 '2027-01-09(KST)'로 고쳤다. 고친 예상 방법은 이렇다 — 관측 창 구간은 시작일로 읽히므로(T4 10/23 과 같은 함정), 예상일 칸에는 창 끝 마감 뒤 첫 KST 자정만 적는다. 나머지 18개 트리거에 구간형 예상일은 없다. 규칙 발동은 없다. 미게시 5회차에서 추가로 채택한 것은 없다.

## 2026-12-07-event-r2 (38회차, 사건·증분 · Tesla 결합 협상 결렬 8-K · CI 실행)

**사건**: SpaceX 와 Tesla 가 12/7 미국 장 개장 전에 각각 8-K(Item 8.01)를 냈다. SpaceX 는 "unable to reach agreement on price and other terms"라고 적었고, Tesla 는 밸류에이션 등 조건에 합의하지 못했다고 적었다. 두 회사 모두 특별위원회를 해산했고, SpaceX 는 독자 전략에 집중한다고 밝혔다. 교환비율·제시 가격·재개 가능성은 없다. Tesla 12/3 주총은 안건 3개가 모두 가결됐고 합병 언급은 없다(Tesla 8-K 5.07, 12/4) (출처: [SpaceX 8-K 2026-12-07](https://www.sec.gov/Archives/edgar/data/1181412/000162828026077534/spcx-20261207.htm) · [Tesla 8-K 2026-12-07](https://www.sec.gov/Archives/edgar/data/1318605/000162828026077532/tsla-20261207.htm) · [Tesla 8-K 2026-12-04](https://www.sec.gov/Archives/edgar/data/1318605/000162828026077324/tsla-20261203.htm)).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $132.01(12/4)은 정규장 전이라 그대로다. 주식수 135.81억주에는 합병 희석을 넣은 적이 없어 바뀌는 칸이 없다.

**트리거·규칙**: T6 을 '대기'에서 '확인(결렬)'로 바꿨다. 예상(2027-1H, 합의 전제)보다 약 1분기 빠르고 결과는 반대다. 예상 방법을 고쳤다 — 협상형 트리거는 결론을 합의·결렬·연장 셋으로 적는다. 규칙 신설 제안 ①(합병 확정 계약)은 '휴면'으로 두었고, 폐기 여부는 다음 월간이 정한다. 약세 논거의 '합병 희석'은 근거가 사라졌지만 규칙 밖이라 확률은 그대로다. 측정층이 이 8.01 을 '대형 계약'으로 잘못 분류한 것은 기록만 했다. 미게시 11/23 사본의 합병 재보도 몫은 결말(양사 8-K)로 채택했고, 나머지 4회차는 추가 채택이 없다.

## 2026-12-07-event (37회차, 사건·증분 · Trump Account 신주 배분 발언 확인 · CI 실행)

**사건**: 머스크가 12/6 X 에 "Hoping to be able to distribute the first SpaceX shares within a week or so"라고 썼다(CNBC 12/6 21:20 EST). 희망 표현이라 판단 근거가 아니다. 회사 약속의 원문(11/25 IR)은 활성 Trump Account 마다 신주 Class A 1주이고, 계좌 수와 일정은 없다. 만들어진 계좌는 약 7,000만 개이고 활성 수는 알려지지 않았다. EDGAR 최신 공시는 여전히 12/4 8-K 다. '국방부 $10억' 보도는 35회차가 처리한 재울림이다 (출처: [CNBC 12/6](https://www.cnbc.com/2026/12/07/spacex-shares-trump-accounts.html) · [SpaceX IR 11/25](https://ir.spacex.com/updates/releases-details/2026/SpaceX-to-Invest-in-the-Next-Generation-of-Americans-2026-r_LYQ5cH94/default.aspx)).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $132.01(12/4)은 미국장 개장 전이라 그대로다. 주식수 135.81억주도 그대로다(신주 상한 추정 약 0.52%, 공시 전).

**기록**: 감시관의 T2(12/8 락업) 연결은 틀렸다 — 신주 증여는 해제 물량이 아니다. T2 `log_check` 에 기록했다. 주식수 미결에 발언과 계좌 수를 더했다. 미게시 5회차는 추가 채택이 없다.

## 2026-12-06-event-r2 (36회차, 사건·증분 · FCC 궤도 데이터센터 면허 원문 확인 · CI 실행)

**사건**: FCC 우주국이 2026-11-25 결정문 DA 26-1273 으로 SpaceX 궤도 데이터센터 위성 최대 1,000,000기(고도 500~1,002km, 50km 껍질 6개)를 '일부 허가·일부 유보'했다. 허가 범위는 예비·비상 관제(TT&C) 무선이다. 우주 쓰레기 경감 계획은 600km 아래만 인정됐고, 그 위는 배치 전 수정 신청이 필요하다. 배치 기한은 1기 2033-11-25 · 10% 2035-11-25 · 50% 2038-11-25 · 나머지 2040-11-25 이고, 못 지키면 무효다. 면허 기간은 15년이다. Viasat·Kuiper·미국천문학회 청원은 기각됐다. 컴퓨트·전력은 결정문이 다루지 않았다. EDGAR 최신 공시는 여전히 12/4 8-K 다 (출처: [FCC DA 26-1273](https://docs.fcc.gov/public/attachments/DA-26-1273A1.txt) · [CNBC 11/25](https://www.cnbc.com/2026/11/25/spacex-fcc-satellite-approval.html)).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. C-2030-1(궤도 데이터센터 매출) 진척은 $0 그대로이고 배경 메모만 남겼다. 기준가 $132.01(12/4)은 새 거래일이 없어 그대로다.

**기록**: 12/03 회차의 미결 'FCC 원문 미발견'을 닫았다. 예상 방법을 고쳤다 — FCC 결정은 보도가 링크한 문서 번호(DA)로 먼저 연다. 결정 11/25 → 엔진 12/6(11일 지연)은 측정층 미결(FCC 우주국 결정 감시)로 기록만 했다. 미게시 5회차는 추가 채택이 없다.

## 2026-12-06-event (35회차, 사건·증분 · '국방부 $10억' 보도 원천 확인 · CI 실행)

**사건**: '국방부가 머스크 네트워크 접속에 약 $10억' 헤드라인의 출처는 Paradigm Press Group 의 GlobeNewswire 홍보 보도자료(12/5)다. 숫자에는 출처가 적혀 있지 않다. 뿌리는 Breaking Defense 11/6 기사의 익명 추정이다. SpaceX 레이저 단말(Plaser)이 SDA·SSC 미사일 경보·추적 위성과 맞지 않아, 번역 위성 12~13기(1기 $1,200만~$1,400만)를 포함한 개편에 최대 약 $10억이 들 수 있다는 내용이다. SSC 는 논평을 거부했다. 번역 위성 시제는 경쟁사 5곳이 만든다. EDGAR 최신 공시는 여전히 12/4 8-K 다 (출처: [Manila Times 게재본](https://www.manilatimes.net/2026/12/06/tmt-newswire/globenewswire/the-pentagon-may-spend-1-billion-just-to-plug-into-elon-musks-network/2484359) · [Breaking Defense 11/6](https://breakingdefense.com/2026/11/key-space-force-satellites-cant-talk-to-each-other-likely-requiring-1b-solution-sources/)).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $132.01(12/4)은 새 거래일이 없어 그대로다.

**기록**: 판단층이 놓쳤던 배경 2건을 A-2032-1 에 메모했다. SDN 백본 $22.9억 OTA(2026-05-26, 기준선 이전 — [DefenseScoop](https://defensescoop.com/2026/05/27/space-force-awards-spacex-contract-backbone-satcom-network/))와 SDA 레이저 단말 연구 계약 $990만(11/12 — [Breaking Defense](https://breakingdefense.com/2026/11/sda-explores-integration-of-spacex-laser-communication-terminals-with-missile-tracking-sats/))이다. 홍보 보도자료가 엔진을 깨운 일과 원 기사 뒤 30일 지연은 측정층 미결로 기록만 했다. 미게시 5회차는 추가 채택이 없다.

## 2026-12-05-event-r3 (34회차, 사건·증분 · $513억 리스 보도 재울림 확인 · CI 실행)

**사건**: 'SpaceX–Apollo 계열 $513억 장비 리스' 보도(crypto briefing·marketscreener·streetinsider)는 32회차가 처리한 8-K(Item 2.03, 12/4 제출)를 옮긴 2차 보도다. 8-K 를 다시 열어 대조했다. 매입가 최대 약 $513억 · 약 5년 · 가중평균 약 8.28% · 금융원가 귀속 임대료 약 $436억 · 15% 선납(약 $77억)이 기록과 같다. EDGAR 에는 그 뒤 새 공시가 없다 (출처: [8-K 2026-12-04](https://www.sec.gov/Archives/edgar/data/1181412/000162828026077444/spcx-20261201.htm) · EDGAR 2026-12-05 KST).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정과 D-2027-1 진척($436억)도 변화 없음. 기준가 $132.01(12/4)은 새 거래일이 없어 그대로다. 12/4 거래량은 사후 수정값 71,364,266주로 바꿨다(이전 기록 70,047,172) (출처: stockanalysis 2026-12-05 KST).

**기록**: 감시관은 이 헤드라인을 T1(4Q26 실적)에 연결했지만 맞는 트리거는 T5 다. 8-K 경로와 뉴스 경로가 같은 사건으로 엔진을 두 번 깨웠다. 둘 다 측정층 몫이라 기록만 했다. 미게시 5회차는 추가 채택이 없다.

## 2026-12-05-event-r2 (33회차, 사건·증분 · OpenAI 모델 공급 새 합의 · CI 실행)

**사건**: OpenAI 가 12/2 자사 공지를 갱신했다. SpaceX 와 새 합의에 이르러 Grok Build(옛 Cursor)에 OpenAI 모델을 유지한다는 내용이다. 8/28 통보한 공급 중단(예정일 11/12, 그날 임시 연장)을 되돌렸다. Astra 모델 접근을 넓히고 사용 보호를 강화했으며, 금액·기간은 공개하지 않았다. SpaceX 8-K·IR 은 없다 (출처: [OpenAI 공지](https://openai.com/index/our-decision-on-cursor-following-its-acquisition-by-spacex/) · EDGAR 2026-12-05 KST).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $132.01(12/4)은 새 거래일이 없어 그대로다. 8월 기준 OpenAI 모델의 Cursor 트래픽 비중은 약 5%(Cursor 포럼 8/29)이고 매출 비중이 아니다. GW당 연매출 정의는 피인수 소프트웨어 매출을 빼므로 C-2027-2 에 닿지 않는다.

**기록**: 정의 `revenue_per_gw` 에 이름 메모(Cursor → Grok Build, 정의 불변)를 달았다. 8/28 통보와 11/12 연장은 판단층이 놓친 사실이라 C 축 미결 질문에 등재했다. 미게시 5회차는 추가 채택이 없다.

## 2026-12-05-event (32회차, 사건·증분 · GPU 마스터 리스 체결 8-K · CI 실행)

**사건**: SpaceX 가 8-K(Item 2.03, 12/4 장 마감 뒤 제출)로 12/1 Apollo 계열 임대인과 GPU 마스터 리스를 체결했다고 공시했다. 장비 매입가는 최대 약 $513억이고 트랜치마다 약 5년이다. 분기 임대료는 금융원가의 1/19 에 가중평균 약 8.28% 이자를 더한 값이다. 금융원가 귀속 임대료는 약 $436억이고, 회사는 트랜치 매입 전에 15% 를 선납한다(전량이면 약 $77억) (출처: [8-K 2026-12-04](https://www.sec.gov/Archives/edgar/data/1181412/000162828026077444/spcx-20261201.htm)).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. D-2027-1 진척은 $440억에서 $436억으로 바꿨다(1차 원천이 Apollo 발표를 대체, 여유 $64억). 기준가 $139.87 → $132.01(12/4, −4.85%)이고 중심 대비 −48% 다. 8-K 는 장 마감 뒤라 하락에 귀속하지 않는다 (출처: 산식 · stockanalysis 2026-12-05 KST).

**트리거·규칙**: T5 를 '확인'으로 바꿨다. 예상 2027-01-07 보다 약 1개월 빨랐다. 남은 몫은 10-K 리스 주석과 트랜치 개시다. 제안 ②(리스 금리 8% 초과 확정)는 조건이 채워졌다. 하지만 미채택 제안이라 숫자에 넣지 않고 다음 월간 회차가 채택을 심의한다. 미게시 12/04 회차의 Amazon New Glenn 120회 계약은 Amazon 뉴스룸 원문으로 채택했다(T4 대기 유지) (출처: `state.triggers_next_12m` · [Amazon 뉴스룸 12/3](https://www.aboutamazon.com/news/amazon-leo/amazon-leo-blue-origin-launch-deal)).

## 2026-12-03-event (31회차, 사건·증분 · '연 $190억 칩' 계산 · Starbase 8~10GW 발언 · 카운티 감면 부결 · CI 실행)

**사건**: TechCrunch(12/1)의 '연 $190억 칩'은 SpaceX 의 계획이 아니라 기자의 계산이다. 머스크의 '2027년 말 연 1GW 궤도 컴퓨트' 기대에 연 약 4,500기와 1기당 칩 약 $400만을 곱했다. SpaceX 공시에는 없고 기사가 든 Nvidia 'Kyber Galaxy' 발표 원문도 찾지 못했다. 머스크는 12/1 X 에 'Starbase 컴퓨트 발전 용량 8~10GW'를 올렸다. 허가 서류 합계는 약 5.05GW(보도)이고, 발언이 말하는 것은 컴퓨트가 아니라 발전 용량이다. 놓친 사실도 하나 채택했다. Cameron County 위원회가 11/17 에 3-2 로 10년 재산세 감면 요청을 진행시키지 않았다(Port Isabel-South Padre Press 11/26).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음(C-2027-1·C-2030-1 배경 기록만). 기준가 $137.50 → $139.87(12/2), 중심 대비 −51%. 10년물 5.06%(12/1)로 월간 입력보다 12bp 높다.

**트리거**: T12 이름과 확인 칸에 카운티 결과·가스터빈 허가 원문을 더했다(터빈 기수는 35기와 43기로 보도가 갈린다). 머스크 발언 2건을 `musk_statements` 에 기록했다. 미게시 4회차는 이미 앞선 회차가 이어받았고 이번 추가 채택은 없다.

## 2026-12-02-event (30회차, 사건·증분 · 뉴멕시코 Grok 소송 · GPU 금융 등급 · Starbase 연료전지 · CI 실행)

**사건**: 뉴멕시코주 법무장관이 12/1 Santa Fe 제1지방법원에 Grok 이미지 생성 소송을 냈다. 청구는 불공정거래법 고의 위반 1건당 $5,000 · 이익 환수 · 금지명령이고 총액은 없다(Organ Mountain News 12/1). 피고 명단은 보도마다 다르다. CNBC(12/1)는 GPU 금융 임대인 쪽 채권에 대한 Moody's 가등급(Class A A3 · Class B Baa1)과 KBRA 의 '리스 개시 때 SpaceX 가 의무를 인식' 견해를 전했다. Bloomberg(11/30)는 SpaceX 의 11/13 TCEQ 대기 허가 신청에 Starbase Bloom 연료전지 약 4.3GW 가 들어 있다고 보도했다. 계약 발표는 없다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $137.92 → $137.50(12/1), 중심 대비 −51%.

**트리거**: T18 에 뉴멕시코 추가 · T5 에 등급·평가사 견해 기록(리스 고정금리 아님) · T12 ② 에 허가 신청 보도 기록(원문 대기). 미게시 11/19 사본이 못 찾은 Moody's 등급을 CNBC 로 채택했다. 나머지 3회차는 추가 채택 없음.

## 2026-12 (29회차, 월간 정기 · 2026-12-02 · CI 실행)

**11월 결산(11월호 대비)**: 확률을 움직인 사건은 R2 하나다 — Flight 15(11/13) Ship 42 타워 캐치, 11/15 r3 인정 → 25/50/25 → **30/50/20**, 확률가중 $32 → $36 · 밴드 $32~$121 → $36~$121 · 중심 $66 → $68. 그 밖의 11월 사건(GPU 금융 약 $440억 가격 결정 · Grok 주 법무장관 소송 · 11월 Starshield 제한 · Vulcan 실패 · Tesla 합병 보도 · 이사 사임 · 로비 등록)은 규칙 조건 밖이다.

**이번 회차 재산정**: 기준선(3Q26 연환산 $583억)·시나리오 숫자 불변, 20% 초과 변경 칸 없음. 10년물 4.99% → 4.94%(11/27) → 할인율 12.74% → 12.69%(표기 12.7%) · 계수 3.317 → 3.303 · 시나리오 가치 76.3/24.1/3.3 → 76.6/24.2/3.3 · 확률가중 35.60 → 35.75(**$36 불변**) · 중심 $68 · 밴드 $36~$121 불변. 기준가 $137.92(11/30, 11월호 대비 +2.4%) · 중심 대비 −51% · AI 내재가치 $1,288 → $1,331십억.

**이정표**: 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1 — 11월호 대비 A-2032-1 미판정 → 진행 1건, 11/09). B-2030-1 비행 칸 3 → 4회 정정, 강세 주당가치 칸 75(10월호 잔존) → 77 정정.

**공시 재무 결측 채움(규약 7항)**: 공모 FWP(2026-06-04)의 FY2025 와 10-Q 9M2025 로 4Q25 매출 $4,960M · 영업손익 −$1,373M · 순손익 −$2,347M · 영업현금흐름 $2,665M(산식), 1Q25 $727M · 2Q25 −$376M · 1Q26 $1,047M · 2Q26 $2,419M 영업현금흐름. CAPEX 는 FWP 값이 부문 표 합계라 정의 미확인으로 비움.

**미게시 회차**: 11/23 사본의 Tesla 10-Q 숫자(SpaceX 지분 공정가치 $2,865M · 매각 제한 2026-12 종료 · Megapack 매출 3분기 $221M)를 원문으로 재확인해 채택(T2·T6 배경). 11/18·19·27 은 추가 채택 없음.

## 2026-12-01-event-r2 (28회차, 사건·증분 · Tesla 합병 '연말 합의' 보도 · 이란 Starlink 보도 · CI 실행)

**사건**: WSJ(11/29, 소식통)가 SpaceX·Tesla 의 전액 주식 합병 합의가 '연말 또는 직후' 가능하다고 보도했다. 보도 스스로 확정 계약은 아니라고 적었다. 합병 8-K·S-4 는 없다(SpaceX EDGAR 최신 11/16 · Tesla 최신 DEFA14A 11/23). WaPo(11/28, 익명)는 이란이 3월 Starlink 로 미군 공격을 지휘했다고 보도했다. SpaceX 는 'patently false', 국방부는 'CENTCOM 보고 기록 없음', 대통령은 'It's possible'(근거 없음)이라고 했다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $133.59 → $137.92(11/30), 중심 대비 −51%.

**트리거**: T6 대기 유지(보도 기록) · T7 ⓗ 에 이란 쟁점 기록(분쟁 개입 정의와 다른 종류, 기준선 이전). 미게시 4회차는 새 채택 없이 이어받기 기록만 남겼다.

## 2026-12-01-event (27회차, 사건·증분 · 12/01 확인점 트리거 13개 점검 · CI 실행)

**점검**: 트리거 13개와 T8 을 공식 원천으로 다시 확인했다. 판정을 바꾼 사실은 없다(무응답·미발견은 사건이 아니다). T8 ① 은 재심 기한(11/27)이 지났고 ECFS 에 재심 청원이 없다 — 개인 제출 처리 대기로 보류. **T15 정정**: SINGULUS 첫 라인 수주 €6,000만 초과(임시 공시 11/10 — 11/14 의 '금액 미공개'는 보도자료만 본 판단).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개 판정 변화 없음. 기준가 $133.35 → $133.59(11/27), 중심 대비 −49%.

**트리거**: '월간 확인점' 날짜가 월간 회차보다 먼저 사건 회차를 깨웠다 — 예상일을 사건 날짜로 옮기고 표시 칸을 줄였다. 미게시 11/27 을 이어받았다.

12~26회차(2026-11-09-event ~ 2026-11-24-event)는 2026-12-13-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유는 아래 1~11회차 때와 같다 — 관제실 데이터 덩어리가 변화 이력 전체를 싣는데, 12/12 회차가 다시 게시되지 못했다(관문 실패 사유는 미확인, 같은 원인의 재발에 대비). 27회차(2026-12-01-event) 이후는 `changelog.md` 에 남아 있다.

1~11회차는 2026-12-09-event 회차가 `reports/changelog.md` 에서 옮겨 왔다. 내용은 한 글자도 바꾸지 않았다. 옮긴 이유: 관제실 데이터 덩어리가 변화 이력 전체를 싣는데, 회차가 쌓여 예산을 넘었다. 그래서 12/08 r2 · 12/09 앞선 실행이 저장소 selftest(test_cockpit)에 막혀 게시되지 못했다. 12회차(2026-11-09-event) 이후는 `changelog.md` 에 남아 있다.

## 2026-11-24-event (26회차, 사건·증분 · Grok 이미지 생성 — 버지니아·오리건 법무장관 소송 · CI 실행)

**사건**: 버지니아(Richmond 시 순회법원, 11/23)와 오리건(Multnomah 카운티 순회법원, 11/22)이 Grok 이미지 생성 문제로 SpaceX 를 제소했다(버지니아 법무장관실 11/23 · CNBC 11/23). 근거는 소비자보호법이고 금지명령·민사벌금·이익 환수를 청구했다. 청구 금액은 공개되지 않았다. 10-Q 주석 16 이 버지니아의 10/19 위반 통지를 이미 공시했으므로, 공시된 우발채무가 현실이 된 것이다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 이정표 29개의 판정도 변화 없다. 기준가는 $127.79 → $133.35(11/23)이고 중심 대비 −49%다.

**트리거**: T18 을 신설했다(확인점 12/01 · 4Q26 10-K). 10-Q 가 통지를 적었는데 트리거로 걸지 않은 것은 예상 방법의 빈틈이었다. 트리거 표시 칸은 짧게 다시 썼다(세부는 detail_* 칸에 보존, 관제실 데이터 예산).

**미게시 회차**: 11/23 분에서는 LL2 Flight 15 재확인과 Tesla DEF 14A(합병 안건 없음)를 채택했다. 같은 날 앞선 실행분은 원천을 다시 열어 채택했다.

## 2026-11-22-event-r2 (25회차, 사건·증분 · SpaceX 로비 등록과 의회 경로 · CI 실행)

**사건**: SpaceX 가 Mehlman Consulting 을 로비 회사로 등록했다. 미 의회 로비 공시(LDA) 등록서 기준으로 효력일은 10/1, 서명·게재일은 11/16 이고 로비스트는 7명이다. 기재 사안은 'AI/SI·통신·우주비행 서비스와 기반 시설 관련 사안 모니터링'뿐이고 우크라이나·Starshield 는 적혀 있지 않다. 사유 헤드라인의 'Starshield 조사와 관련한 고용'은 보도(Kyiv Post 11/21 — Fox News 인용, 5명)가 붙인 연결이다. 같은 주 하원 정보위 Himes(2027-01 위원장 예정)가 11/20 CEO 에게 서한을 보냈다. 서한에는 'It is difficult for me to continue supporting the authorization of funding' 이라는 문장이 있다(CNN 11/20 보도, 원문 미공개, 기한 없음).

**판단**: T7 경로 표에 ⓗ(Himes)를 더했다. 경로 표에 빠져 있던 회사 앞 서한 3건도 소급 등재했다. ⓘ 는 상원 4인 → SpaceX 법무 부사장(10/19, 기한 11/2)이다. ⓓ2 는 Blumenthal → SpaceX(10/22, 9문항 11/5 · 브리핑 11/12)이고 원문으로 확인했다. ⓖ 는 상하원 6인 → SpaceX(10/23, 기한 10/31)이고 역시 원문으로 확인했다. 세 서한 모두 공개된 답변은 찾지 못했다. ⓓ 의 '11/12 SpaceX 브리핑'은 정정했다. 국방장관 앞 서한이 요구한 것은 국방부 관리 브리핑이다. 로비 등록과 서한은 계약·예산 조치가 아니라 E-2027-4 배경일 뿐이다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 29개 판정도 변화 없다(진행 24 · 미판정 4 · 미달 1). 기준가 $127.79(11/20)는 그대로다(새 거래일 없음, 재확인) · 중심 대비 −47%. 10년물 5.04%(11/19).

**트리거**: T7 예상 방법을 수정했다. 11/20 에 '회사 앞 서한도 검색'으로 고쳤지만 수정 전 시기를 다시 훑지 않았다. 앞으로 방법을 고친 회차는 사건 시작일(10/13) 이후 전체를 다시 훑는다. 다음 확인점은 12/01(ⓕ 11/30 + 1일)이고, 그다음은 2027-01(ⓗ 위원장 교체)이다. ③ 재발 후보는 판정 대기를 유지한다(11/17 이후 새 정부 발표 없음).

**미게시 회차**: 11/08 사본의 회사 앞 서한(10/19)을 상원 외교위 보도자료로 재확인해 채택했다. 11/19 사본의 ⓓ 는 원문 대조로 정정했다. 11/12·18 은 추가 채택이 없다.

## 2026-11-22-event (24회차, 사건·증분 · AI 고객 B — Anthropic CEO 의 'high quality' 발언 · CI 실행)

**사건**: Anthropic CEO Amodei 가 CNBC(Sorkin) 인터뷰에서 SpaceX 컴퓨트가 'high quality' 이고 'We're enjoying working with SpaceX' 라고 했다. 미래에 무엇을 할지는 장담할 수 없다고도 했다(wccftech 11/20 보도, 영상 원문 미확인). CEO 도 11/18 DealBook 에서 'Anthropic 은 10GW 추가를 원한다'는 말을 전했다(wccftech 11/19). 1차 원천에서 확인한 것: Anthropic 은 11/18 공모가 $83(기본 9억 8,000만주 · $813.4억)로 가격을 정했고 11/19 에 거래를 시작하며 424B4 를 냈다(EDGAR). SpaceX 의 해지 통지 8-K 는 없다(최신 11/16 SC 13G/A).

**판단**: 발언 두 건은 후보 표에만 올렸다. 11/11 전언('2027 중반 이후 연장 안 함')은 확인도 부정도 되지 않았다 → T14 대기 유지. T14 check ① 의 대상을 최종 424B4 로 바꿨다(원문은 용량 초과로 미열람). 통지 주체는 '보도상 양측'으로 새로 기록했다(TechTimes 11/16). 제안 ⑤는 조건(해지 통지 공시)이 없다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1). 기준가 $127.79(11/20)는 그대로다(새 거래일 없음) · 중심 대비 −47%. 11/20 거래량이 124,419,426 → 124,737,116 으로 사후 수정됐다. 10년물 5.04%(11/19).

**트리거**: T14 — 확인점(12/01·2027-02·2027-04-02) 사이에 발언 보도가 끼어든 것이라 예상 틀림은 아니다. 감시관의 T1 연결은 틀렸다. T7 재검색에서 새 정부 발표는 없었다.

**미게시 회차**: 11/12 사본의 Anthropic 전언에 상대방 CEO 반응을 더했다. 11/08·18·19 는 추가 채택이 없다.

## 2026-11-21-event (23회차, 사건·증분 · $400억 GPU 금융의 가격 결정 — 약 $440억 증액 · CI 실행)

**사건**: Apollo·Goldman 이 11/20 공식 보도자료로 SpaceX GPU 금융의 가격 결정을 발표했다. 규모는 약 $440억이고, 초과 청약으로 증액했다(8-K 10/26 원금 약 $400억). 용도는 Nvidia Vera Rubin, 지상 컴퓨트이고 리스 개시는 2027-1H 다. 채권은 3개 부분 약 $321억이다(Reuters 11/20). A3 $251.7억은 2033-04 만기 8.259%, A2 약 $44억은 2031-04 만기 7.66%, B $25.64억은 2033-04 만기 8.36% 다. Bloomberg 에 따르면 11/19 에 채권 $320억이 판매됐고, 같은 날 우량 회사채 평균은 5.95% 였다. 발행인은 Saturn Funding Trust(SpaceX 와 무관한 WHCO 계열)이고 KBRA 예비 등급은 A-(11/16)다. SpaceX 는 약 5년 hell-or-high-water 금융리스로 임대료를 낸다. 체결 8-K 는 없다.

**판단**: D-2027-1 진척은 $400억 → **$440억**이다(정의상 부외 차량 조달액, 여유 $100억 → $60억). 판정 연도 전이라 미판정을 유지한다. 채권 가중 약 8.19%(산식)는 임대인 조달 원가이고 리스 고정금리가 아니다. 제안 ② 심의는 보류를 유지한다(미채택 제안이라 숫자 입력 없음). 대주단의 '칩은 지상에' 요구는 FT 인용 보도뿐이라 미확인이다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1). 기준가 $138.43(11/19) → **$127.79(11/20, −7.69%)** → 시가총액 $1,736십억 · AI 내재가치 $1,194십억(39/46/60배) · 중심 대비 −51% → **−47%**. 10년물 5.04%(11/19).

**트리거**: T5 — 확인점(12/01·2027-01-07) 사이에 감시관이 먼저 깨웠다. 예상 틀림은 아니다. 남은 몫은 마스터 리스 체결 8-K(고정금리·원금 증액 여부·사용 장소 조항)다. 감시관의 T1 연결은 틀렸다.

**미게시 회차**: 11/18·19 사본이 예고한 판매·금리를 결과(Bloomberg·Reuters·Apollo)로 대체했다. 11/08·12 는 추가 채택이 없다.

## 2026-11-20-event (22회차, 사건·증분 · Google 의 New Glenn 궤도 컴퓨트 발사 계약 · DealBook 합병 보상 발언 · 미게시 11/18·19 이어받기 · CI 실행)

**사건 — Google**: Google 공식 블로그(11/19)가 Project Suncatcher(TPU 탑재 궤도 컴퓨트 위성)의 첫 전용 대형 발사를 Blue Origin New Glenn 으로 2029-1Q · 태양동기궤도에 하겠다고 밝혔다. 위성 수·금액은 미공개이고 SpaceX 언급은 없다. 첫 시제기는 SpaceX Transporter-18 로 올라갔다(보도). C-2030-1(SpaceX 자체 궤도 데이터센터 매출)의 배경으로만 기록했다. 감시관의 T1 연결은 틀렸다.

**사건 — DealBook**: CEO 가 11/18 '합병이 Tesla 보상 조건을 채우는 것은 unreasonable and not right' 라고 말했다(Benzinga 인용). 발언이라 후보 표에만 올렸다(T6). 공시는 없다.

**이어받기(11/18·19, 원문 재열람)**: $400억 조달의 임대인 쪽 SPV 채권 판매 개시(Bloomberg 11/17), 7개 부분·$355억 7.75%·8.3%·Apollo 약 $200억 선대출(Semafor 11/18) — 같은 $400억이고 리스 고정금리가 아니다, 체결 8-K 없음(T5). T7 ⓒ 11/18 기한은 공개 답변 없이 경과했고 **예상이 틀렸다** — 다음 확인점은 새 경로 ⓕ(상원 외교위 Shaheen·Coons → SpaceX 서한 11/13, 기한 11/30) + 1일 = 12/01. 11월 Starshield 제한은 대통령이 11/17 '점령지 제한 유지'라고 밝혔으나 공식 인정·독립 확인이 없어 판정 대기다. NSSL Lane 2 3사 최대 한도 합산 $9.85억 증액은 수주가 아니다(T13).

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1). 기준가 $137.36(11/16) → **$138.43(11/19, −3.53%)** → 시가총액 $1,880십억 · AI 내재가치 $1,338십억(44/51/68배) · 중심 대비 −50% → **−51%**. 10년물 5.07%(11/18).

**관제실 데이터**: 11/18·19 는 저장소 selftest(test_cockpit) 실패로 게시되지 못했다. 화면에 그려지는 트리거 13개·규칙 R5·이정표 5개의 이력 문장을 화면 밖 칸(log_*)으로 옮기고 현재 상태만 남겼다. 지운 내용은 없다.

## 2026-11-17-event (21회차, 사건·증분 · Samsung 위성 칩 보도 · 캐치·Vulcan 재울림 · CI 실행)

**사건 — Samsung 보도**: 서울경제(11/15·16)가 Samsung 이 Austin 공장에 18nm FD-SOI 용량을 확보해 Starlink 위성용 STM32V8 을 2030 전후 생산할 계획이라고 보도했다. 익명 업계 인용이고 회사 발표는 없다. 1차 원천으로 확인되는 것은 둘이다. NIST CHIPS 사업 페이지(Samsung Austin Semiconductor 최대 $4.745B · Austin FD-SOI 확장은 항공우주·국방·자동차용 · 2030 가동 · SpaceX 언급 없음)와 ST 2025-11-18 발표(SpaceX 가 STM32V8 을 Starlink 레이저 링크에 채택)다. 이 둘을 이은 것은 보도다. 계약·물량·금액 공시가 없어 **T17(위성 칩 공급망)** 을 신설해 기록만 했고, 판단층 입력은 없다.

**공시**: SC 13G/A(11/16) — 이사 Antonio Gracias, Class A 457,614,684주 · 5.5%(사건일 9/30). Form 4/A(9/30)의 '거래 후 460,624,307주'와 다르지만 원문에 계산 기준이 없어 두 값을 병기했다.

**재울림**: 캐치·Vulcan 실패를 한 헤드라인으로 묶은 보도였고 새 사실은 없다. Vulcan 원인이나 우주군 후속 공식 발표도 없다. 11월 Starshield 제한은 1급 보도가 늘지 않았다(Forbes·The Hill·DroneXL 은 재서술) → 판정 대기 유지.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 **변화 없음**. 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1). 기준가 $139.11(11/13) → **$137.36(11/16, −1.26%)** → 시가총액 $1,865십억 · AI 내재가치 $1,323십억(44/51/67배) · 중심 대비 −51% → **−50%**. 10년물 5.15%(11/13).

**미게시 회차**: 11/06·07·08·12 에 이번 회차의 재확인(ⓓ·ⓔ 공개 답변 없음 · EDGAR 새 공시는 13G/A 뿐 · 재울림만 · 관련 8-K 없음)을 `absorbed_by` 로 덧붙였다.

## 2026-11-16-event (20회차, 사건·증분 · 11월 둘째 Starshield 제한 · 경쟁 Vulcan 실패 · CI 실행)

**사건 — 놓쳤던 것**: 11월 둘째 Starshield 속도 제한(약 11/9~, 전선·일시 점령지, 시속 161km 상한). 우크라이나 대통령이 11/12 '체계적 제한'(CNBC 11/12)이라고, 11/13 '5일째, 기술 문제라는 설명은 믿지 않는다'(Ukrainska Pravda 11/14)라고 했다. SpaceX 는 '기술 문제'(대리대사 Sienik 전언, RBC-Ukraine 11/15)라고 했고, 공개적으로는 'This is false. There has been no change.'(Axios — Kyiv Independent 11/14 인용)라고 답했다. 11/12 부터 보도됐지만 직전 네 회차가 잡지 못했다.

**판단**: 분쟁 개입 2건째는 **판정 대기**다. 정의의 '기술 장애가 아닌 결정'이 다투어지고 있고 1급 보도는 1곳(CNBC)뿐이다. 원인이 다툴 때의 판정 규칙을 결과 전에 확정했다(E-2027-3 `progress.candidates[0].resolve_rule`). E-2027-3 은 이미 미달(1건)이라 상태 불변이다. 제안 ④ 는 미채택이라 숫자에 반영하지 않는다.

**경쟁**: ULA Vulcan LV-01(11/15 17:40:30 UTC) 발사 실패 — LL2 'Launch Failure' · ULA '비행 10분 만에 이상' · Amazon Leo 위성 40기 손실 · Amazon 이 산 Vulcan 38회 중 첫 비행 · ULA 첫 전면 실패 · 원인 미상. T4·T13 에 기록했다. R5 는 2027 말 요금제 출시 여부로만 판정하므로 발동하지 않는다.

**확률·가치·이정표**: 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · −51% **변화 없음**. 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1). 기준가 $139.11(11/13) 그대로 · 10년물 5.10%(11/12) · EDGAR 새 공시 없음.

**트리거**: T7 — 'ⓒ 11/19 대기 · 변화 없음'이라고 적은 동안 ③(재발 후보)이 공개 보도되고 있었다. 원인은 의회 경로 응답만 검색한 데 있다. 앞으로는 T7 확인 때 우크라이나 대통령·국방부의 Starlink·Starshield 발표(최근 7일)를 매 회차 검색한다. 캐치 보도 재울림은 11/15 r3 가 처리했다.

**미게시 회차**: 11/06·07·08·12 에 이번 회차의 재확인(ⓓ·ⓔ 공개 답변 없음 · EDGAR 불변 · LV-01 1차 기록으로 교체 · 관련 8-K 없음)을 `absorbed_by` 로 덧붙였다.

## 2026-11-15-event-r3 (19회차, 사건·증분 · Flight 15 Ship 캐치 근거 충족 — R2 발동 · CI 실행)

**사건 — 두 번째 1급 보도**: Bloomberg 11/14 'Elon Musk's SpaceX Catches Starship Rocket in Landmark Texas Landing'(Loren Grush). bloomberg.com 원문은 403 이라 Spokesman-Review 의 Bloomberg 바이라인 게재본으로 본문을 대조했다: 발사탑 기계 팔이 기체를 잡아 낙하를 멈췄고, Super Heavy 캐치 시도는 중단됐다. AP(Marcia Dunn, 11/14)도 같은 내용이다(약 165마일·14바퀴·Starlink 26기, SpaceX '열차폐 포함 기체 전반이 잘 작동한 것으로 보인다'). AP 는 규약 ⑤의 열거 밖이라 교차 확인으로만 썼다. LL2 재조회: 갱신 2026-11-14 21:31:56 UTC · Ship success=true. SpaceX 공식 비행 요약은 여전히 미확인이고, FAA 사고 조사 지정은 검색 0건이다. EDGAR 새 공시 없음.

**판단**: 결과 전에 정한 근거 요건(LL2 success + 1급 2곳: CNBC·Bloomberg)을 충족했다 → **R2 발동**. 확률 25/50/25 → **30/50/20**. B-2027-1 Ship 회수 0 → 1회로 두 조건이 모두 1회 이상이 됐다. 횟수 이정표에 조기 달성 규칙을 적용하는 읽기를 확정했다(`state.definitions.count_milestone_early` — 분기 안 횟수로 2개 분기 연속). 4Q26 1개 분기만 충족이므로 '진행'을 유지하고, 2027 첫 회차에 누적 충족이면 '달성'으로 판정한다.

**확률·가치·이정표**: 확률가중 $32 → **$36**(0.30×76.3 + 0.50×24.1 + 0.20×3.3 = 35.6, 시나리오 가치·할인율 불변) · 밴드 $32~$121 → **$36~$121** · 중심 $66 → **$68** · 기준가 $139.11(11/13) 대비 −53% → **−51%**. 29개 판정 변화 없음(진행 24 · 미판정 4 · 미달 1). 10년물 5.10%(11/12).

**트리거**: T3 — 직전 회차의 '12/01 에 근거 보강' 예상은 틀렸다. 같은 날 감시관이 다시 깨웠고, Bloomberg 기사는 11/14 에 이미 있었다(검색이 못 잡은 것을 '없음'으로 읽었다). 이에 따라 1급 보도의 '없음'은 도메인 한정 검색과 바이라인 게재본 경로까지 거친 뒤에만 적는다. 남은 확인점 12/01 은 FAA·부스터 사유 공식 기록·Flight 16 면허다. T7 ⓒ 11/19 대기.

**미게시 회차**: 11/06·07·08·12 에 이번 회차의 재확인을 `absorbed_by` 로 덧붙였다. 11/08 이 기다리던 Flight 15 Ship 캐치를 확정했고, 나머지 회차에는 추가 채택이 없다.

## 2026-11-15-event-r2 (18회차, 사건·증분 · Flight 15 결과 확정 — Ship 42 귀환, R2 판정 대기 · CI 실행)

**사건 — 1차 기록**: LL2 상태 'Launch Successful'(갱신 2026-11-14 21:23:58 UTC) · 업데이트 21:23 UTC 'Starship Ship 42 has returned to Starbase.' · Ship 착륙 success=true · 부스터 착륙 success=false(멕시코만 착수). CNBC(1급, 11/14 16:14 EST)는 발사탑 기계 팔로 궤도 귀환 상단을 처음 잡았다고 보도했고, Space.com 라이브도 같은 내용이다(약 2120 GMT). SpaceX 공식 비행 요약은 도구에서 열리지 않았고, 다른 1급 보도의 캐치 기사는 찾지 못했다. FAA 의 Flight 15 사고 조사 지정도 찾지 못했다.

**판단**: **R2 판정 대기(근거 1/2)**. 결과 전에 확정한 근거 요건은 LL2 success + (공식 요약 또는 1급 보도 2곳)이다. 지금은 LL2 와 1급 1곳뿐이다. 출처끼리 엇갈리지는 않지만 요건을 결과에 맞춰 낮추지 않는다. B-2027-1 Ship 회수 칸은 '0회 확정 + 판정 대기 1건'(`pending_count`)이고, 상태는 진행 그대로다. 근거가 채워지는 회차에 R2 발동(→ 30/50/20)과 회수 1회를 함께 기록한다(`state.definitions.ship_recovery.pending`).

**확률·가치·이정표**: 25/50/25 · $32 · 밴드 $32~$121 · 29개 판정 **변화 없음**. 기준가 $139.11(11/13) 그대로 — 새 거래일 없음. 10년물 5.10%(11/12).

**트리거**: T3 — 결과는 측정층 LL2 결과 확정 감지가 11/16 날짜 확인점보다 먼저 깨웠다(예상 틀림 아님, 날짜는 보조). 남은 근거 보강은 확인점 **12/01**. T7 ⓒ 11/19 대기.

**미게시 회차**: 11/06·07·08·12 에 이번 회차 재확인(T7 공개 자료 없음 · EDGAR 불변 · LL2 결과 확정 · 관련 8-K 없음)을 `absorbed_by` 로 덧붙였다.

## 2026-11-15-event (17회차, 사건·증분 · Flight 15 Ship 귀환 전 — R2 정의 확정 · CI 실행)

**사건 — 시각 대조**: 측정층이 11/15 00:00 KST 에 깨웠는데 Ship 42 귀환 예정은 11/15 06:20 KST(11/14 21:20 UTC)다. 작성 시점 LL2 는 'Payload Deployed', Ship 착륙 결과 null(갱신 11/14 10:48:08 UTC)이었다. 부스터 취소 사유는 SpaceX 중계 해설의 '유도·항법 문제 감지'(TNW 11/14 인용)로, 공식 요약은 아니다. FAA 사고 조사 지정은 찾지 못했다.

**판단**: R2 미발동. **R2 '회수 성공' 정의를 결과 전에 확정**(`state.definitions.ship_recovery`): 궤도 투입 후 타워 캐치·지상 착지로 기체를 되찾은 경우만 센다. 해상 착수·캐치 중 전손은 제외하고, 재비행 인증은 요구하지 않는다. 근거는 LL2 success + 공식 요약 또는 1급 보도 2곳이다. B-2027-1·T3 에도 같은 정의를 쓴다.

**확률·가치·이정표**: 25/50/25 · $32 · 밴드 $32~$121 · 29개 판정 **변화 없음**. 기준가 $139.11(11/13) 그대로 — 새 거래일 없음.

**트리거**: T3 확인점 11/15 → **11/16(KST)**. 예상 틀림을 기록한다: 날짜 확인점은 자정에 울려 그날 아침 사건을 못 본다 → 확인점은 사건 시각 이후 첫 KST 자정. T16 — 10-Q R25 법적 절차 10건에 9/18 반독점 소송이 없다(충당금 $350M), 확인점은 4Q26 10-K. T7 ⓓ 11/12 브리핑 공개 자료 없음 → ⓒ 11/19.

**미게시 회차**: 11/06·07·08·12 에 이번 회차의 재확인(T7 재검색 · EDGAR 목록 · LL2 · 관련 8-K 없음)을 `absorbed_by` 로 덧붙였다. 새로 채택한 사실은 LL2 기록뿐이다.

## 2026-11-14-event (16회차, 사건·증분 · Starship Flight 15 — Ship 궤도 도달·부스터 상실, Ship 회수 전 · CI 실행)

**사건 — 1차 기록**: Flight 15 발사 2026-11-13 22:47:36 UTC(LL2, 'Payload Deployed'). Ship 42 궤도 도달·Starlink V3 26기 배치(Spaceflight Now). 부스터 B22 는 자동 중단으로 타워 캐치 대신 멕시코만으로 갔고 착수 직전 폭발했다(Spaceflight Now·AP, 사유 미공개). Ship 귀환·캐치는 11/14 21:20 UTC 전후 예정 — 작성 시점 미발생. '서해안 항공편 SpaceX 잔해로 중단'은 하와이 교통국 게시뿐이다(같은 시간대 FAA 전국 지상 정지는 관제 통신 문제 — 보도). FAA 공식 확인 없음.

**판단**: R2 미발동. B-2027-1 궤도 투입 1 → 2회(Ship 회수 0), B-2027-2 의 2026 참고값 3 → 4회. 부스터 상실은 이정표 입력 아님.

**확률·가치·이정표**: 25/50/25 · $32 · 밴드 $32~$121 · 29개 판정 **변화 없음**. 기준가 $139.11(11/13, 직전 $143.16 대비 −2.8%) → 시가총액 $1,889십억 · AI 내재가치 $1,347십억(45/52/68배) · 밴드 중심 대비 −53%. 10년물 5.10%(11/12).

**트리거**: T3 확인점 11/14 → **11/15(KST)**(다중 일 비행은 예정 귀환 시각 기준, 예상 방법 수정) · T6 에 텍사스 법무장관 당선인 Johnson 의 'tremendous scrutiny'(Bloomberg 11/12 인터뷰)·12월~2027 초 합의 가능 보도를 기록 · T7 ⓓ 11/12 경과(공개 자료 없음) → ⓒ 11/19 · **T14 신설**(Anthropic 연장·해지) · **T15 신설**(Starmind 태양전지 — SINGULUS 11/10) · **T16 신설**(프론티어 AI 개발 중지 소송, SF 상급법원 11/12 + 9/18 연방 반독점 소송).

**미게시 회차**: 11/12(API 한도 정지)·11/14 앞선 실행을 원문 재열람으로 흡수. 사본의 '€6,000만 초과'·'33기 중 1기 정지'는 쓰지 않았다. 다음 회차 첫 작업은 R2 '회수 성공' 정의 확정이다(결과 보기 전에).

## 2026-11-11-event-r2 (15회차, 사건·증분 · 국방부 OSC, 경쟁 발사사 2곳에 조건부 대출 확약 · CI 실행)

**사건 — 원천 대조**: 헤드라인 '국방부, SpaceX 경쟁사에 $3억 조건부 대출'(mezha.net·mlq.ai) = 국방부 전략자본국(OSC) 확약 2건의 합 — ① Stoke Space $1.5억(10/26, Cape Canaveral 두 번째 발사대 · Nova Block 2 저궤도 15톤급, 2029 첫 비행 예정) ② Rocket Lab $1.5억(11/9, Neutron 첫 발사 이후 비행 빈도 — 회수 선박·복합재·엔진 생산·회전 인프라). 둘 다 금융 종결 전 재무·법률·기술·투자·실사 요건이 남은 확약, 금리·만기 미공개. war.gov 원문 403 — 전재(newsroomamerica)·1급 보도(Air & Space Forces·Defense Daily)로 교차. LeoLabs $1.5억(우주 감시, 11/5)은 다른 사건. 'Falcon 9 2028 이후 상업 예약 중단'은 9월 보도의 전재 — 회사 공식 일정 없음, 판정에 쓰지 않음. SpaceX 8-K·IR 없음(EDGAR 최신 11/06).

**판단**: 두 경쟁 기체 모두 비행 전이고 대출은 확약 단계 — E-2027-4(연방계약)·축 B 발사 사업의 배경만. E-2027-4 progress_reason 에 배경 한 줄.

**확률·가치·이정표**: 25/50/25 · $32 · 밴드 $32~$121 · 29개 판정 **변화 없음**(신설 제안 없음 — NSSL 배정 변화 규칙은 첫 공식 변화 후 월간 몫). 기준가 $143.16(11/10) 그대로(같은 날 실행, 새 종가 없음) → 시가총액 $1,944십억 · AI 내재가치 $1,402십억 불변. 10년물 4.88%(11/9).

**트리거**: **T13 신설**(국방 발사 공급 다변화 — 대출 종결·Neutron/Nova 첫 비행·Falcon 9 퇴역 공식화·NSSL 배정, 확인점 12/01 → 2027-1H) · T12 new 표식 해제 · T3 상태에 오후 재확인(LL2 불변) · T7 상태에 '변화 없음' · 나머지 변화 없음.

**미게시 회차**: 10/29·11/06·11/07·11/08 은 이미 흡수 — 오후 재확인(EDGAR·LL2·T7)을 `absorbed_by` 에 덧붙임. 새 미결: 측정층 몫 — 경쟁 발사 감시가 Amazon Leo·New Glenn 이름만 본다(Neutron·Nova 밖) · 감시관이 이 사건을 어느 트리거에도 잇지 못함(등재만).

## 2026-11-11-event (14회차, 사건·증분 · Starbase 가스발전·슈퍼컴퓨트 단지 약 $240억 — 시 공고 원문 확인 · CI 실행)

**사건 — 원문 확인**: Bloomberg·Reuters 11/9 '$240억 텍사스 데이터센터·가스 발전소'의 원천 = Starbase 시 공청회 공고 PDF(파일 작성 11/6, RGV Business Journal 11/8 이 링크) — 직접 열람. 신청인 Space Exploration Technologies Corp. · 가스 발전소 + 슈퍼컴퓨트 시설 건설·소유·운영 · 초기 단계 추정 자본투자 약 $240억(여러 단계·확장 가능) · 약 444에이커(Brownsville 동쪽, Cameron County 재산 ID 171887, Cameron County Enterprise Zone) · **2026-12-09 19:00 시 위원회가 재산세 감면(세법 제312장)·경제개발 협정(지방정부법 제380장) 승인 심의**. 원문에 없음: 발전 용량·컴퓨트 규모·감면 조건·고용·일정·조달. 보도상 TCEQ 신청(35기 약 748MW · NOx 연 248.86톤)은 원문 미확인 — 쓰지 않음. SpaceX 8-K·IR 없음.

**판단**: C-2027-1(명판 컴퓨트 GW) 입력 아님 — 748MW 는 발전 용량. $240억 = 3Q26 CAPEX $19,593M 의 약 1.2분기분(산식), 단계·조달 미공개라 D-2027-1·시나리오 입력 아님.

**확률·가치·이정표**: 25/50/25 · $32 · 밴드 $32~$121 · 29개 판정 **변화 없음**(신설 제안 없음 — 자가 발전 인허가 규칙은 축 E 데이터센터 환경 규제 이정표와 함께 월간 몫). 기준가 $142.12(11/9) → **$143.16**(11/10, +0.77%) → 시가총액 $1,944십억(latest.json 1,943.0) · EV $1,893십억 · −54% · AI 내재가치 $1,402십억 · 배수 46/54/71. 10년물 4.88%(11/9). 데이터 기록: stockanalysis 의 11/9 종가 142.12 → 142.07, 거래량 103,182,512 → 103,473,158 사후 수정.

**트리거**: **T12 신설**(Starbase 단지 — 12/9 의결 → 확인점 12/11 KST · TCEQ 신청 원문 · 회사 공시 · 주 데이터센터 정책) · T1 check 에 감시관 오연결 기록 · T3 상태에 11/11 재확인(LL2 NET 11/13 유지, 11/10 22:06 UTC 갱신) · T7 상태에 '변화 없음' · T10 note 에 같은 자가 가스 발전 구조 한 줄 · 나머지 변화 없음.

**미게시 회차**: 10/29·11/06·11/07·11/08 은 이미 흡수 — 재확인한 사실(EDGAR 후속 공시 없음·LL2·T7 무응답)을 `absorbed_by` 에 덧붙임. 새 미결: 측정층 몫 — 지방정부 공고·TCEQ 는 감시 원천이 아님(원문 11/6 → 엔진 11/11) · 감시관의 T1 연결 오류(등재만).

## 2026-11-10-event (13회차, 사건·증분 · Starship Flight 15 '11/13 이중 캐치' 재보도 확인 · CI 실행)

**사건 — 새 사실 없음, 재확인만**: 감시관 보도 2묶음(11/13 Flight 15 · 부스터+Ship 동시 캐치)은 11/09 회차가 SpaceX 11/7 공지·LL2 로 이미 기록한 날짜의 재보도. 1차 원천 재확인(11/10): LL2 NET 2026-11-13 22:45 UTC 'To Be Confirmed' · 창 종료 11/14 00:00 UTC · 갱신 11/9 23:06 UTC · Pad 2. FAA Flight 15 면허 수정 발급 확인 안 됨(NSF·Teslarati 11/5, FAA 페이지 403). EDGAR·IR 최신 11/06 그대로.

**재울림 점검**: 측정층 due 의 T7 '예상일 도래 11/6'·T1 뉴스 묶음·8-K 5.02·신디케이션·Qualcomm·Meridian 은 11/04~11/09 회차 처리분 — 새 공시·공개 답변 없음(T7 ⓓ 11/12·ⓒ 11/18 미도래).

**확률·가치·이정표**: 25/50/25 · $32 · 밴드 $32~$121 · 29개 판정 **변화 없음**(R2 는 Ship 캐치 결과로만 발동, 신설 제안 없음). 기준가 $134.27(11/6) → **$142.12**(11/9, +5.85%, 귀속 안 함) → 시가총액 $1,930십억(latest.json 1,929.0) · EV $1,879십억 · −54% · AI 내재가치 $1,388십억 · 배수 46/53/70. 10년물 4.86%(11/6). 데이터 기록: stockanalysis 의 11/6 거래량 115,599,839 → 115,494,958 사후 수정.

**트리거**: T3 상태에 11/10 재확인 추가(예상일 11/14 KST 유지 — 예상 틀림 없음) · T7 상태에 '변화 없음(옛 예상일 재울림)' 추가 · 나머지 변화 없음.

**미게시 회차**: 10/29·11/06·11/07·11/08 은 이미 흡수(2026-11 · 2026-11-09-event) — 재확인한 사실을 `absorbed_by` 에 덧붙임, 11/08 의 '고객 A = Google' 은 채택 안 함. 새 미결: 측정층 몫 — 같은 트리거·같은 날짜 재보도로 엔진을 깨우지 않는 규칙(등재만).

## 2026-11-09-event (12회차, 사건·증분 · ① CEO '정부 매출 10% 미만' 발언 보도 ② 8-K 이사 사임 ③ T7·T3 예상일 경과 · 미게시 11/06·07·08 흡수 · CI 실행)

**사건 ① — 발언은 후보 표에만, 드러난 사실은 정정**: CEO 11/6 X 게시(Investing.com·Dallas Express·TNW 전재, 원문 미열람) — '정부 기관 지급이 이번 분기 매출의 10% 미만, 1년 뒤 5% 미만' · '3Q 16.6%·2025 약 1/5' · '정부가 원치 않는 계약은 기꺼이 해지, 말만 하라'. 공시 없음. **그 '16.6%' 가 10-Q R12 의 '고객 A'(3Q26 16.6%·3Q25 23.9%·9M26 17.3%·9M25 21.6%, 세 부문 모두) 와 같다** — S-1 은 FY2025 단일 10% 초과 고객을 **미 정부 20.9%(약 $39억)** 로 공시(2차 인용 2곳), 10-Q 는 '다른 10% 초과 고객 없음'(Google 계약 보도 월 $9.2억 = 분기 18.9% 면 따로 떴어야 함) → **고객 A = 미 정부. 11월호·9~11회차·미게시 11/08 의 '고객 A = Google' 정정**(숫자 불변, 상대방만). 산물: **A-2032-1(정부·군 매출 $200억, 2032) 미판정 → 진행** — 3Q26 정부 매출 $2,419M(0.166 × 14,575) · 3Q25 $1,333M(0.239 × 5,576) → +81% · FY2025 $3,903M · 연환산 약 $97억(하한 — 해외 정부 제외). 비율 하락(23.9 → 16.6%)은 AI 매출 분모 효과. 비중이 10% 아래로 가면 집중도 표에서 사라져 측정 경로가 끊긴다(T1 check). 발언의 산술: 정부 매출이 3Q 수준이면 '10% 미만' = 4Q 매출 $242억 초과(판정 아님). S-1 원문 문장 직접 열람은 미결(다르면 되돌림).

**사건 ② — 8-K 11/06(Item 5.02)**: Class B 이사 Donald Harrison(2015-02 취임, Google 글로벌 파트너십·기업개발 사장) 11/4 즉시 사임 — '이견 없음', 후임·사유·위원회·별첨 없음. IR 11/06 동일. 보도(aiweekly 10/21, TechCrunch 인용 — 단일 출처)는 그를 Tesla 합병 특별위 6인 중 1인으로 적었다 — 구성 변화 공시 없음. Alphabet 13F(6/30) 5억 5,119만주(현재 주식의 약 4.1%, 11/6 약 $740억)·보도상 컴퓨트 계약 — 변화 공시 없음. Google(보도): '파트너십 지지'. 사임과 합병 심의의 관계는 어느 원문도 말하지 않는다.

**예상일 경과**: T7 ⓓ Blumenthal 답변 11/5·ⓔ 백악관 11/6 — 공개 답변 미발견(의원실·Reuters·AP), '미공개'로 기록(거부 아님), 2건째·해외 계약 이탈 없음 → E-2027-3 1건 유지. T3 Flight 15 — 11/8(FAA 내부 계획일) 미비행, SpaceX 11/7 X 공지 NET 11/13 '규제 승인 대기'(LL2 11/13 22:45 UTC 'To Be Confirmed', NOTAM 11/14~19), FAA 면허 미발급 → 예상 틀림('계획일 = 발사일' 전제) 기록, 확인점 11/14(KST), 결과는 LL2. T4 Vulcan LV-01 11/13 'Go for Launch'.

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(발동 규칙 없음, 신설 제안 없음) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 중 **A-2032-1 만 미판정 → 진행**(채점표 진행 24 · 미판정 4 · 미달 1 — 사건이 아니라 정정의 산물). 약세 논거 '(Google 90일 해지)' → 'Anthropic·Google 90일 해지(보도) / 정부 16.6% 는 CEO 가 축소 공언' · 제안 ⑤ 상대방 표기 정정(조건·숫자 불변). 기준가 $135.84(11/4) → **$134.27**(11/6, +8.62%; 사이 11/5 −9.05% $123.62·저가 $120.39 — 나스닥 급락·중간선거 결과(민주당 양원 다수, 보도) 겹침, 귀속 안 함) → 시가총액 $1,823십억(latest.json 일치) · EV $1,772십억 · −51% · AI 내재가치 $1,281십억 · 배수 42/49/65. 10년물 4.84%(11/5). 데이터 기록: stockanalysis 의 11/4 종가 135.84 → 135.92, 거래량 135,280,836 → 135,443,382 사후 수정.

**트리거**: **T1** check 에 '10-K 집중도 표에서 고객 A(미 정부) 줄 소멸 여부 — CEO 공언의 유일한 공시 확인점, 사라지면 A-2032-1 은 10-K 정부 매출 서술로' 추가(감시관의 T1 연결은 이번엔 맞음). **T3** 예상일 11/8 → 11/14(KST)·예비 11/20, prev 오류 기록. **T6** 상태·check·note 에 Harrison 사임·특별위 구성·Class B 공석·Tesla 12/3 주총 추가. **T7** 예상일 11/6 → 11/13 → 11/19, paths ⓓ·ⓔ '기한 경과 — 미공개'. **T4** LV-01 Go 기록. T2·T5·T8~T11 변화 없음.

**미게시 회차 흡수**: 11/06·11/07·11/08 사건 회차(probe/ 브랜치 — selftest 실패·관제실 예산 초과)를 `unpublished_runs` 에 등재하고 8-K·IR·LL2·가격을 1차 원천으로 재확인. 11/08 의 '고객 A = Google 16.6%' 는 본 회차가 정정.

**직전 회차 정정·해소**: 정정 — 위 '고객 A' (11월호 1-4·0-3, 9~11회차). 해소 — '정부 고객 표기' 부분 해소 · 'Flight 15 NET 11월' → 11/13 · T7 ⓓ·ⓔ 기한 경과 · 'Tesla 특별위 진행' 부분 해소(보도상 6인). 새 미결: S-1 집중도 주석 원문 · 4Q26 10-K 고객 A 줄 소멸·계약 해지 8-K·중간선거 공식 확정 · 특별위 잔여 구성·Alphabet 3Q 13F · Flight 15 FAA 면허·결과 · T7 ⓓ 브리핑 11/12·ⓒ 11/18 · CEO X 게시물 원문 URL.

## 2026-11-05-event (11회차, 사건·증분 · ① $400억 GPU 리스 신디케이션 협의 보도 ② Qualcomm 의 Starlink Mobile 지상망 계약 발표 · CI 실행)

**사건 ① — 보도, 새 공시 없음**: Bloomberg 11/4(Reuters 전재, 독립 확인 못 함) — Goldman·Apollo 가 약 $400억 금융 패키지의 일부를 투자자에게 팔기 위해 협의, 정식 신디케이션 전 최대 $5억 선매 요청. 2차 전재(PANews·Phemex)가 옮긴 세부: 임대인 측 조달 = **$83억 선순위 담보대출(Goldman 주도) + 복수 채권 트랜치(Apollo 주 인수·PIMCO 참여)**, **리스 선납 $70억** 포함 **약 $473억** Nvidia Rubin 칩, 인도 2027-1H, 5년. 8-K 10/26 재열람 — 원금 약 $400억·고정금리는 '가격 결정 시'·조건부 연말 전 종결·2027-1H 개시, **선납·대출/채권·PIMCO·총액 언급 없음**. 세 서술(10/23 3트랜치 · 8-K 금융리스 · 11/4 대출+채권)은 임차인-임대인 리스 vs 임대인 조달로 층이 다르다 — 모순 아닌 보충, 임대인 측 숫자는 SpaceX 공시 대상이 아니라 원문이 없을 수 있다. $473억 − $70억 = $403억 ≠ 약 $400억은 정의 차이 — 채택·역산 안 함. '8.3%'(Semafor 금리)와 '$83억'(대출)은 다른 양. 선납 $70억은 조달이 아니라 SpaceX 현금 유출(사실이면 유동성 입력) — 미확정. SpaceX·Apollo·Goldman 공식 확인 없음, 8-K·IR RSS 최신 10/26.

**사건 ② — 사실(상대방 회사 공식 발표)**: Qualcomm 11/4 보도자료(도구는 제목만 렌더, 본문은 FoneArena·Converge Digest 전재 + Reuters·CNBC·UPI) — SpaceX 가 Starlink Mobile 전국 지상 5G 망에 Dragonwing **QRU100(RU)·QDU100(DU) + Layer 1**, **64T64R Massive MIMO**(2GHz 중대역 — Malladi: 보통 3.5GHz 이상), 매크로 타워, **2027 부터 수만 개 사이트**, 다년, **금액·타워 파트너·사이트 수 미공개**, Qualcomm '최대 5G 계약'. SpaceX 가 RU·DU 하드웨어와 L2·L3 를 직접 개발, 800MHz(Grain, 최대 14MHz 페어드) 커버리지층. SpaceX 측은 Starlink SVP Nicolls 인용('first fully-integrated nationwide satellite and terrestrial network')뿐 — **8-K·IR 없음**. Qualcomm 8-K 11/4 는 실적(2.02), 10-K 전문검색 'SpaceX' 0건. **EchoStar 3Q26 10-Q(11/3)**: 무선 매출 $905,152천(3Q25 $936,571천·2Q26 $929.0M)·OIBDA $109,036천·'SpaceX Transactions' 면허 장부가 $8,667,276천·종결 시기 불확실·Boost 협의 언급 없음 · 가입자는 보도(7.193M, 18.2만 순감, ARPU $39.10).

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(발동 규칙 없음, 신설 제안 없음 — 금리·금액이 없다) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 23 · 미판정 5 · 미달 1) — D-2027-1(임대인 측 조달은 이미 $400억 부외 차량으로 셈, 계상 2027)·A-2028-1(Starlink Mobile = 위성 + 자체 지상망) 배경만. 기준가 $141.31(11/3) → **$135.84**(11/4, −3.87%, 장중 2개월여 저점 — Qualcomm 발표·신디케이션 보도·중간선거 다음 날·Qualcomm 실적일 겹침, 귀속 안 함) — 가격 의존 산술값만 갱신(시가총액 $1,845십억 = latest.json 일치 · EV $1,794십억 · 밴드 중심 대비 −51% · AI 내재가치 $1,303십억 · 배수 43/50/66). 10년물 4.95%(11/3) 메모. 데이터 기록: stockanalysis 의 11/3 거래량이 73,291,157 → 73,241,993 으로 사후 수정.

**트리거**: **T5** 부분 확인 유지 — 신디케이션 = 8-K 의 '가격 결정' 단계 시작(예상 틀림 아님), 월간 확인점 12/01 추가 + 2027-01-07 유지, check ④(신디케이션 완료 보도 → 체결 8-K 4영업일) 추가. **T9** 를 'ⓐ Boost/EchoStar 거래 + ⓑ 자체 구축(Qualcomm)' 두 경로로 확장, check ⑦ 장비·타워·CAPEX 공시 ⑧ Qualcomm 인프라 매출 ⑨ 2GHz 지상 운용 개시 조건 추가, ⑥ EchoStar 3Q26 10-Q 확인 기록. T11 `new` → false. T7 ⓓ 11/5·ⓔ 11/6 미도래 · T8 ② 보증금 11/4 **확인 불가**(ICFS·fcc.report 403) · T3 Flight 15 NET 11월 · T4 Vulcan LV-01 11/13 'Go for Launch'.

**설계 과제 등재(월간 몫, 추정 금지)**: ⓐ A-2028-1 'Starlink Mobile(D2C) 매출 별도 공시 $30억'에 지상망 가입자 매출 포함 여부 ⓑ 시나리오 Connectivity 전제에 지상망 CAPEX·운영비 칸. **측정층 몫(등재만)**: 뉴스 감시관이 신디케이션 보도를 **T1(4Q26 실적)에 연결** — T5 사건이다 · DA 26-1078 보증금은 FCC ICFS 미배선이라 확인 불가. 발언 후보 표에 Nicolls(SpaceX)·Malladi(Qualcomm)·Shotwell '2028 초 개시'(3Q 콜, StockTwits 인용) 추가.

**직전 회차 정정·해소**: 정정 없음 · 'EchoStar 3Q26 10-Q' 미결 → 부분 해소(무선 매출·OIBDA·SpaceX 면허 장부가 확인, 가입자·3Q 보전액은 XBRL 밖). 새 미결: Bloomberg 원문(403)의 $83억·$70억·$473억 1차 확인 · 선납 $70억 지급 주체·시점 · Qualcomm 보도자료 본문 · 지상망 CAPEX·사이트 수·타워 파트너의 SpaceX 공시 · EchoStar 10-Q 본문의 Boost 가입자·보전액.

## 2026-11-04-event (10회차, 사건·증분 · 머스크 공동 디렉터 국방부 자문위(Project Meridian) FACA 소송 제기 보도 감지 · CI 실행)

**사건 — 사실, 그러나 SpaceX 는 당사자 아님**: 2026-11-02(월) CREW·Public Citizen·POGO 가 워싱턴 D.C. 연방지법에 **국방부·국방장관 Hegseth·연구공학차관 Emil Michael** 을 제소. Hegseth 9/30 메모(1쪽 — Michael 에게 MITRE 를 통해 위탁하라고만 지시, 머스크·Luckey·Gingrich 이름 없음)로 세운 자문위 'Project Meridian: The Future of Warfare'(공동 디렉터 머스크·Luckey·Gingrich 는 연설·국방부 보도자료, 120일, 보고 기한 2027-01-28, 공개 보고서 최대 30쪽 + 비밀 부속서)가 연방자문위원회법(FACA)을 어겼다는 청구 — 헌장 없음·회의 비공개(9/30 SCIF·10/1)·기록 미공개·구성 불균형(MITRE 명단 3 + 17, 21명 중 19명 민간). 머스크·Luckey 는 '주요 방산 계약자의 지도자이자 이해관계자'(소장, 보도 인용 — 계약 유도 사실은 주장 안 함). 청구: 메모 무효화·FACA 준수 전까지 활동 금지·기록 공개·제언 실행 금지. 제출만으로 활동 정지 아님. 국방부·MITRE 무응답, 머스크 SGE 지위 10/6 이후 미공개. SpaceX 8-K·성명 없음(EDGAR 최신 10/26). NPR 10/06: SpaceX 2026 국방 계약 $80억 초과(정부 공고 집계)·국방부 Grok 사용. 소장 PDF 2종·9/30 메모·국방부 보도자료는 도구 렌더 불가·403 — 원고 측 발표 3곳 + 보도 4곳 + 전재로 교차. 원천 차이 기록: 회의 순서(9/30 첫 모임 vs 국방부 '10/1 전체 첫 회의') · Anduril 해군 계약 $20억(Common Dreams) vs 최대 $29억(OCBJ) — 미채택.

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(발동 규칙 없음, 신설 제안 없음 — 손익 경로가 특정되지 않음: SGE 면 18 U.S.C. §208, 제언이 드론·우주 우선이면 E-2027-4 상방 배경, 둘 다 미확정) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 23 · 미판정 5 · 미달 1) — E-2027-4 는 NPR $80억 초과를 참고값으로만(progress null 유지, USAspending 미집계). 기준가 $136.37(11/2) → **$141.31**(11/3, +3.62%, 미국 중간선거일 — 귀속 안 함) — 가격 의존 산술값만 갱신(시가총액 $1,919십억 = latest.json 일치 · 밴드 중심 대비 −53% · AI 내재가치 $1,377십억 · 배수 46/53/70). 10년물 4.91%(11/2) 메모. 데이터 기록: stockanalysis 의 11/2 거래량이 91,121,974 → 90,995,429 로 사후 수정.

**트리거**: **T11 신설**(Project Meridian FACA 소송 — 가처분·피고 답변(송달 후 60일)·SGE 지위·1/28 보고 확인점, 12/01 → 2027-01-29). T9·T10 `new` → false. T7 ⓓ 11/5·ⓔ 11/6 · T8 ② 보증금 11/4 는 미국 11/3 기준 미도래 — 변화 없음.

**설계 공백 등재(월간 몫)**: 축 E 가 '머스크 리스크' 를 이름으로만 갖고 이정표가 없다 — 9/30 자문위 복귀·10/2 Politico·10/6 NPR 이해충돌 기사가 10·11월호 어디에도 없었고 소송(11/2)이 나서야 뉴스 감시관이 잡았다. 측정층 몫(등재만): 뉴스 감시관 질의에 'CEO 정부 역할·이해충돌' 종류 유무 · 법원 기록은 여전히 감시 원천 아님. 정부 측 발언 1건(국방부 대변인 10/6 'MITRE 책임·이해충돌 보호 장치') 후보 표에 기록.

**직전 회차 정정·해소**: 정정 없음 · 해소 없음(모든 확인점 미도래). 새 미결: 소장 원문·사건번호·판사·가처분 · 머스크 SGE 지위 · 메모·보도자료 원문 · 위원 전체 명단 · 국방부 대응 · 10-K Item 1A 의 CEO 정부 역할 문구.

## 2026-11-03-event (9회차, 사건·증분 · NAACP Clean Air Act 소송 기각 신청 기각 + Boost Mobile 협의 보도 감지 · CI 실행)

**사건 ① — 사실**: 미시시피 북부 연방지법이 **2026-10-30** xAI(SpaceXAI)·MZX Tech 의 기각 신청을 기각 — Southaven 가스터빈 발전소(Colossus 2 전력원)는 미시시피 SIP 상 '이동 오염원'이 아니라 허가 면제 대상이 아니고, NAACP 에게 법정 원고적격이 있으며, 시민소송 조항은 합헌. **10/19 에는 법무부의 기각 신청도 기각**(개입만 허용, 항소심 정지 기각). 본안·예비금지명령(5/6 신청) 미판정. 회사는 이 소송(4/14 제소)을 **10-Q R25 에 이미 공시**했고 소송 충당금 $350M(전 사건 합산). 원고 측 자료: 터빈 27기(2025-08~12, 6월 자료 57기) · 잠재 NOx 1,700톤/년 초과(4/14) → 5,000톤·PM 400·포름알데히드 47톤 초과(10/30). MDEQ 영구 허가 대상 수(27 vs 41)·명령 원문 전문·담당 판사는 미확인.

**사건 ② — 보도 단계**: WP 11/2(Reuters 도 보도) — SpaceX 가 EchoStar 와 Boost Mobile **인수 또는 망 접근** 예비 협의, 머스크–Ergen 10월 회동, Verizon·AT&T·T-Mobile 은 MVNO 용량 판매 거절. **SpaceX·EchoStar 8-K·성명 없음**(EchoStar 최신 8-K 10/2 는 DISH DBS 회생 종료) → 판정에 쓰지 않음. 공시된 관계: 스펙트럼 50+15MHz 매입(약 $170억 + AWS-3 약 $26억)·이자 보전 최소 2027-11-30·선급 $856M·Boost 가입자 D2C 접근. EchoStar 2Q26 무선 가입자 738만(−11.8만)·무선 매출 $929.0M·SpaceX 보전액 $413.7M(상반기).

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(발동 규칙 없음, 신설 제안 없음) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 23 · 미판정 5 · 미달 1) — A-2028-1(Boost)·C-2027-1(터빈 소송 → 명판 GW) 배경 기록. 기준가 $134.72(10/30) → **$136.37**(11/2, +1.2%) — 가격 의존 산술값만 갱신(시가총액 $1,852십억 · 밴드 중심 대비 −52% · AI 내재가치 $1,310십억 · 배수 43/50/66). 10년물 4.94%(10/30) 메모.

**트리거**: **T9 신설**(Starlink Mobile 지상망 — Boost/EchoStar 거래 확인점: 8-K·FCC 이전·MVNO 동의·스펙트럼 거래 최종 종결·10-K, 확인점 12/01 → 10-K) · **T10 신설**(Colossus 가스터빈 소송 — 예비금지명령·중간항소·MDEQ 허가·10-K, 확인점 12/01 → 10-K). T8 check 에 'Boost/EchoStar 지상망 거래는 T9 로' 명시. T3·T4·T5·T7·T8 변화 없음(T7 ⓓ·ⓔ·T8 ② 기한 미도래).

**판단층 감시 공백 기록**: 10·11월호가 10-Q 법적 절차 주석을 열지 않아 보도 감시가 4일 늦게 잡은 사건을 공시가 11일 먼저 말하고 있었다 → 월간 회차 준비 항목에 10-Q/10-K 법적 절차 주석 열람 고정(open_questions). 측정층 몫: 법원 기록은 네 감시 어느 것의 원천도 아니다. 뉴스 감시관의 `trigger_id: null` 분류는 옳았다 — 붙을 자리(T9·T10)를 이번에 세웠다.

**직전 회차 해소**: '10-Q 법적 절차 원문 미열람' → 부분 해소(R25·R83 열람, Item 1A 는 미열람). 새 미결: 명령 원문·판사·예비금지명령 일정 · MDEQ 허가 원문 · Boost 협의 Reuters 원문·양사 입장 · EchoStar 3Q26 10-Q · 축 E 데이터센터 환경 규제 이정표 신설 여부(월간 몫).

## 2026-11 (8회차, 월간 정기 · 2026-11-01 · CI 실행)

**기준 분기 불변(3Q26)** — 10/23 월간 회차 이후 9일간 새로 확인된 사실로 해부를 갱신. 새 분기 숫자는 없다.

**확률·가치**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(발동 규칙 없음). 할인율 12.9% → **12.7%**(미국 10년물 5.13% → **4.99%**, FRED 2026-10-27) → 확률가중 **$32 불변**(반올림 전 31.6 → 32.0, 강세 $75 → $76). 멀티플 $81~121(LSEG 2027 매출 약 $1,100억 채택 유지 — 비귀속 약 $1,806억은 미채택) · 밴드 $32~$121 · 중심 $66. 기준가 $144.75(10/22) → **$134.72**(10/30, −6.9%; 직전 회차 $148.58 대비 −9.3%) → 시가총액 $1,830십억 · EV $1,779십억 · **AI 내재가치 $1,476 → $1,288십억**(43/50/65배). 시나리오 숫자는 같은 기준선(3Q26 연환산 $583억)에서 재산정 — 20% 초과 변경 칸 없음.

**새 사실**: ① **고객 B = Anthropic**(Bloomberg 10/29, 관계자 — 회사 미확인): 2029 년까지 최대 $1,205억 · 12월부터 월 약 $31억 · 2027 초부터 90일 해지 가능 → 상위 2개 고객(Google 포함) 모두 2027-1H 해지 선택권 ② **Fitch 10/28 BBB+ 불변** — $400억 리스는 1차 레버리지 지표 제외(보조 지표), EBITDA 에서 리스 상각·이자 차감, 총부채 $380억(9/30), 레버리지 2026 말 약 1.5배 → 2027 약 1.0배 ③ **FCC 10/29** D2D(SCS) 최대 482MHz NPRM 만장일치(GN 26-281·23-65, 60일 의견) + 1675–1695/2020–2025MHz 경매안 — 2020–2025MHz 상향은 '허가'에서 '경매' 경로로 ④ **국방부 감찰관 10/27 조사 거부**(상원 9인 요청, 공군 이관, AP 10/28) ⑤ **루이지애나 스페이스포트 PILOT 소송**(10/26, 공개회의법 위반 8건 주장, 연 $2,500만·25년, SpaceX 피고 아님) ⑥ Flight 15 정적 점화 완료(B22 10/25 · Ship 42 10/28), FAA 면허 미발급, LL2 NET 11월 ⑦ Vulcan LV-01 **11/13 확정**(40기) ⑧ 10/22 락업 28%(최대 13억주) 해제일 −9.1%.

**10월호 정정 1건**: 12/8 락업 "약 40%(보도)" → 424B4 원문 **최대 7억 9,760만주(5.9%)**(8월 가격 조건부 4억 5,580만주 미충족 — 2차 출처). 큰 물량은 2027 연장 락업 17억 6,000만주(4Q26 실적 후 20% → 3/18 → 1Q27 후 → 5/17 → 6/12 → 2Q27 후)와 머스크 보유분(2027-06-12).

**이정표**: 29개 판정 변화 없음(진행 23 · 미판정 5 · 미달 1) — 전부 2026-11 줄 추가. 배경 갱신: B-2027-2(Flight 15 상태) · C-2029-1(고객 B 정체·해지권) · D-2027-1·D-2028-1(Fitch) · E-2027-3(감찰관 거부는 같은 사건의 후속 — 2건째 아님) · E-2027-4(Starshield 계약 확대 요구는 요청 단계) · E-2028-1(인도 2025 인가 보유·상용 미개시 확인, 4개국 미확인이라 미판정 유지).

**규칙 신설 제안 ⑤(미반영)**: 상위 2개 AI 고객 중 하나의 해지 통지·계약 축소가 회사 공시로 확인 → 약세 +10 / 강세 −5. 이유: R6(2029 갱신) 앞의 2027~2028 공백. 제안 ③은 Fitch 코멘트로 전제 더 약화 기록. 제안 ④ 미발동(2건째·계약 이탈 공식 발표 없음).

**트리거(12개월 재작성, T1~T8)**: T2 물량 정정(797.6M) + 2027 연장 락업 일정 · T3 확인점 **2026-12-01**(FAA 계획 약 11/8 · LL2 NET 11월) · T4 12/01 유지(LV-01 11/13) · T5 2027-01-07 유지 · T6 공시 없음 · **T7 예상 틀림 기록 + 경로별 표(paths) 재설계** — 6회차 '하원 30일 → 11/19' 하나로 본 것이 틀렸다(다섯 경로, 첫 응답은 상원→감찰관 거부 10/27) → 확인점 **11/06 → 11/19 → 2027-1H** · T8 ⑥ 확인(NPRM 단계), 11/27 유지.

**미게시 회차 기록**: 2026-10-29 사건 회차(감찰관 거부 감지)는 관문 실패(검증관 결과 파일 문장의 준법 검사 + 저장소 selftest)로 main 에 들어가지 않았다 — 취재를 1차 원천(상원 외교위 10/15·AP 10/28)으로 재확인해 본 회차가 흡수. 회차 사슬은 7 → 8.

**S-1 분기 재무 기입(규약 7항)**: 4Q25·4Q24 결측은 424B4 용량 초과(10MB)·분기 표 부재로 **비워 둠**(추정 금지). 다음 회차 F-페이지만 따로 여는 조회 시도.

**직전 회차 해소**: 고객 B 정체(부분 — 보도) · 12/8 락업 원문(해소) · FCC 10/29 결과(해소) · 우크라이나 후속 ①(부분 — 감찰관 경로 종결) · LV-01 일정(부분 — 11/13 확정, 요금 미공표). 새 미결: Anthropic S-1 원문 · Flight 15 면허 · T7 ⓑ~ⓔ 답변 · 482MHz NPRM 의견 마감 · 루이지애나 소송 일정 · E-2028-1 4개국.

## 2026-10-28-event (7회차, 사건·증분 · Amazon Leo Globalstar 인수 FCC 승인 보도 감지(T4 연결) · CI 실행)

**사건**: 보도는 사실 — FCC 우주국·기술국·국제국이 **2026-10-27 DA 26-1160**(GN Docket 26-134) 으로 Globalstar 면허·허가의 Amazon 이전을 **조건부 승인**(1999/2004 LoA 준수 유지 · Yippy 청원 기각 · 재심 청구 30일). 거래 가치 **$11.57B**(명령 원문; 보도자료·Reuters $11.5B) · 주당 $90.00 현금 또는 Amazon 0.3210주 · 종결 **2027 예정**(조건: HIBLEO-4 마일스톤 등, Globalstar 8-K 2026-04-14) · Apple 20% 지분 종결 후 취득 예정 · 승인 스펙트럼 약 25MHz(= C-3 서비스 링크 8.725 + 16.5). **T4 가 묻는 사건이 아니다** — T4 는 소비자 상용 개시 지역·요금, 이것은 D2D(위성-휴대폰) 인수 허가. leo.amazon.com 10/28 요금·지역 없음. SpaceX 8-K·IR 없음, Globalstar 8-K 없음(EDGAR 전문검색).

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(R5 는 2027 말 판정, 이 사건과 무관) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 23 · 미판정 5 · 미달 1). 기준가 $146.90(10/26) → **$148.58**(10/27, +1.1%) — 가격 의존 산술값만 갱신(시가총액 $2,018십억 · 밴드 중심 대비 −56% · AI 내재가치 $1,476십억 · 배수 49/57/75).

**같은 달의 거울 사건(미기록이었음)**: **SpaceX 자신의 FCC D2D 허가 DA 26-1078(2026-10-06)** — 15,000기 VLEO 9개 궤도면, 미국 내 SCS·MSS 조건부 허가, **2GHz MSS/AWS-4·H·AWS-3 운용은 EchoStar 2단계 종결(2027-11-30 전후) 후**, 보증금 11/4 · 50% 발사 2032-10-07 · 전량 2035-10-07. 측정층(공시·IR·발사)에도 10/23 월간 회차에도 없었다 — 8-K·IR 대상이 아닌 규제 사건은 네 감시 모두 놓친다(FCC ICFS·EDOCS 미배선, 측정층 몫으로 등재). A-2028-1(D2C 매출 별도 공시 $30억) 배경 사실로 기록, 상태 불변. Shotwell '2세대 Starlink Mobile 2027 발사·연말 서비스' 는 발언으로만 기록.

**경쟁 시간표**: **D2D 축 신설** — Amazon 은 Globalstar(위성 약 24기 · Apple SOS·Find My · 단말 78만 대)로 들어오고 2028 부터 자체 D2D 최대 5,105기(FCC 심사 중). 판정: D2D 는 2028 이후 실질 위협, 소비자 광대역 판정(2027~2028)과 별개.

**트리거**: **T8 신설** — D2D 규제·거래 확인점(DA 26-1160 재심 기한 11/26 → **11/27 KST** · DA 26-1078 수락 11/5·보증금 11/4 · Amazon D2D 5,105기 허가 · Globalstar 종결 8-K · EchoStar 2단계 · FCC 10/29 공개회의 D2D 500MHz 표결). **T4 예상 틀림 기록** — 10/23 전제 'Vulcan LV-01 10/29' 가 11월(LL2 월 단위)로 밀렸고 Ariane 64 LE-04(11/23)가 먼저. 확인점 12/01 유지(근거를 'LE-04·LV-01 결과 + 요금 게시'로) + 2차 확인점 2027-01-04(2026년 내 개시 공언 만료). T4 의 check 에 'D2D 는 T8 로' 명시. T5(2027-01-07)·T7(11/19) 변화 없음.

**직전 회차 해소**: 'Vulcan LV-01 10/29' 미결 → 11월로 밀림(부분 해소, 요금 미공표 유지). 새 미결: DA 26-1078 전문 뒷부분·ICFS 수락 기록 · FCC 10/29 공개회의 결과 · Amazon D2D 허가·Globalstar 종결 8-K · C-3 허가 명령 번호 · 측정층 2건(감시관의 T4 연결 느슨 · FCC 원천 미배선).

## 2026-10-27-event-r2 (6회차, 사건·증분 · 우크라이나 Starlink 제한 보도 감지 · CI 실행)

**사건**: 뉴스 감시관이 10/27 감지한 "Starlink Services Return To Normal For Ukraine"(fakti.bg·Silicon UK)은 **10/24(토) 우크라이나 국방부 공식 발표의 3일 늦은 전재**. 원 사건: **2026-10-13 부터 약 11일간** 우크라이나군 Starlink·Starshield 단말이 **시속 약 160km 초과 이동체에서 끊기는 속도 제한** — 기술 장애가 아닌 결정에 의한 제한(우크라이나 대통령·국방부·대통령 고문 공식 발표 + Reuters 10/15·10/23·10/24 + WSJ 10/21; 해제 당일 CEO "약관 위반 → 지난주 허점 닫음" 시인은 발언·교차 확인용). 10/24 국방부: 시속 400km 초과에서 접속 안정. **지시 주체 미확정**(Reuters: 백악관 내부 / WSJ: CEO / 양쪽 부인). 하원 DeLauro·McCollum → 국방장관 조사·30일 내 보고 요구. **SpaceX 공식 성명·8-K 없음**(EDGAR 최신 10/26 GPU 리스 8-K).

**이정표**: **E-2027-3 '분쟁 개입 재발 0건' 진행 → 미달(1건)**. 정의 신설 2건(state.definitions): ① `conflict_intervention` = 분쟁 당사국 서비스의 **비기술적** 제한·차단·조건부 제공, 확인 = 정부 공식 발표 AND 1급 보도 2곳, **지시 주체 무관** ② `zero_event_milestone` = 0건 이정표는 기준선(2026-09-02)부터 판정 연도 말까지 누적, 1건 확인 시점에 미달(조기 달성 규칙의 거울). 채점표 진행 24 → **23** · 미달 0 → **1** · 축 E 연속 미달 **1**(재산정 규칙 3).

**확률·가치**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(R1~R6 에 지정학 조건 없음, 규칙 밖 조정 금지) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 기준가 **$146.90 동일**(10/26 종가 — KST 19시대 실행이라 새 종가 없음). 가격 의존 산술값 변화 없음.

**규칙 신설 제안 ④(미반영)**: 분쟁 개입 **2건째** 정부 공식 확인 또는 해외 정부 Starlink 계약 해지·대체 조달 **공식 발표**(IRIS²·Eutelsat 전환 계약 등) → 약세 +5 / 강세 −5. 이유: 약세 논거에 지정학이 빠져 있다.

**트리거**: **T7 신설** — 국방부 조사 보고(서한 10/19 + 30일 → **2026-11-19** 추정) · 해외 정부 계약 이탈 공식 발표 · 재발. T4(12/01)·T5(2027-01-07) 변화 없음.

**걸린 숫자**: 3Q26 기업·정부 Connectivity 매출 $2,127M/분기(10-Q R12, Connectivity $5,248M 의 40.5%) — 우크라이나 매출·단말 수는 미공시, 계약 이탈은 미관측. 10-Q Item 1A 위험요인은 본 회차 미열람(미결 등재).

**감시 공백 기록**: 제한 시작(10/13)·Reuters 단독(10/15)·복구 발표(10/24)는 모두 미감지, 사건 후 3일째 전재만 감지 — 판단층은 11/01 월간 회차에서 직접 재확인.

## 2026-10-27-event (5회차, 사건·증분 · T5 8-K 공시 감지 · CI 실행)

**사건**: **8-K 제출 2026-10-26(Item 8.01, 별첨 없음)** — 2026-10-24 Apollo Global Management 운용 법인과 **약 $400억 마스터 금융리스 확약서** 체결. 임대인이 Nvidia Vera Rubin GPU·장비를 사서 SpaceX 에 리스, 트랜치별 기간 약 5~5.25년, 분기 선불 임대료 = 금융원가 1/20 + 미상환 잔액 고정금리 이자 + 경상비, 종결 연말 전 예정(조건부), 리스 개시 2027 상반기. **고정금리 미정**(체결 전 가격 결정). 담보·보증·콜·전환·워런트 언급 없음 → 증자 요소 없음. IR 보도자료: Apollo·Goldman 주도(Goldman 단독 구조화), 앵커 BlackRock·GSAM·KKR 자문 계정. 보도 vs 원문: Bloomberg 10/23 '사모 채권 3트랜치·SPV 부외' → 원문 '리스 스케줄 트랜치·금융리스'. CEO 10/25 '종결' → 원문은 확약.

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음** · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 24 · 미판정 5). 기준가 $147.49(10/23) → **$146.90**(10/26) — 가격 의존 산술값만 갱신(시가총액 $1,995십억 · 밴드 중심 대비 −55% · AI 내재가치 $1,453십억). D-2027-1 progress_parts 에 확약값 $400억(2027 개시 예정)·증자 0건 기록, 판정은 2027.

**정의 보완(state.definitions.additional_financing.year_attribution)**: 조달 계상 연도 = **리스 스케줄 개시 연도**(확약·종결 연도 아님) → 이 $400억은 2027 조달, D-2027-1 여유 $100억.

**규칙 신설 제안(미반영)**: ② 를 '채권 금리' → **'마스터 금융리스 고정금리 8% 초과 확정(체결 8-K 또는 10-K 주석)'** 으로 읽음, 심의 보류. ③ 은 전제('부외')가 회사 표현('금융리스')과 어긋남 — 개시 후 첫 10-Q 에서 폐기 여부 결정.

**트리거 T5 예상 틀림·수정**: 10/26 회차가 '2.03 기한 경과 후 10/31~11/06' 으로 좁힌 것이 틀렸다(10/23 회차의 10/26~11/06 창은 맞았음). 회사는 체결 다음 영업일 8.01 자진 공시. 수정: 확인점은 '예상일 + 1일(KST)', 1차 감지는 측정층 사건 감지, 공시 의무 유무로 '안 나올 수 있다' 추정 금지. T5 → **부분 확인**, 잔여 확인점(체결 8-K·고정금리) **2027-01-07**.

**직전 회차 해소**: '$400억 조달 공시 원문' 해소(금리만 잔여). 'CDS 197.6bp' 미해소 유지. 무위험금리 메모: 10년물 5.00%(10/23).

## 2026-10-26-event (4회차, 사건·증분 · T5 확인점 도래 · CI 실행)

**사건**: 8-K **여전히 없음**(2026-10-26 EDGAR: 8-K 최신 10/20, 전체 최신 10/22 S-8·10-Q). CEO 가 10/25(미국) X 에서 "$400억 GPU 부채 종결 · 대부분 콜러블 · GPU 2027 1·2분기 도착"을 밝혔으나 **경영진 발언 — 이정표 후보로만 기록**. Bloomberg 10/23(전재): **SPV 부외 구조**(Atlas SP 운용, Goldman 주도·Apollo 선도, PIMCO 검토), 사모 3트랜치(후순위 약 $250~300억 · 기타 약 $100억 · 추가 최대 $50억), 후순위 8%대 중반 논의 후 가격 재협상. 종결·가격 확정은 어느 공시·보도로도 확인 안 됨.

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음** · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 24 · 미판정 5). 기준가 $144.75(10/22) → **$147.49**(10/23) — 가격 의존 산술값만 갱신(시가총액 $2,003십억 · 밴드 중심 대비 −55% · AI 내재가치 $1,461십억).

**정의 신설(state.definitions.additional_financing)**: '추가 조달' = 회사 직접 부채 + **회사가 지급의무를 지는 부외 차량의 조달액**(경제적 실질 기준, Valor 실패한 세일앤리스백 $12,897M 선례). '증자'에 SPV 지분의 주식 교환·전환 구조 포함. 판정은 원문 대기.

**규칙 신설 제안 ③(미반영)**: 부외 차량이 10-K/10-Q 에서 연결 부채로 인식 확정 → 약세 +5. 제안 ② 는 8-K 대기 유지.

**트리거 T5 예상 방법 수정**: '8-K 가 반드시 나온다'는 전제가 틀렸다(부외 SPV 면 Item 2.03 비대상 가능). 확인점 **10/31**(8-K 4영업일 기한 10/29~30 경과 후) ~ 11/06, 그 뒤 8-K 없으면 **10-K 부외 주석·IR 자료**로 확인 경로 전환. `check` 를 3경로로 확장.

**직전 회차 정정·해소**: 10월호 '대출 $100억 + 채권 $300억' 분할 → **FT 10/06(Reuters 10/07 전재) 원출처 확인, 강등 해제**. 'CDS 197.6bp' 미해소. 무위험금리 메모: 10년물 4.96%(10/22) — 다음 월간 회차 입력.

## 2026-10-23-event (3회차, 사건·증분 · T4·T5 예상일 도래 · CI 실행)

**사건**: 없음 — 두 트리거 모두 예상 구간 시작일(2026-4Q)에 울렸으나 **8-K 도, Amazon Leo 요금 공표도 없다**(2026-10-23 EDGAR·leo.amazon.com 확인).

**확률·가치·이정표**: 강세 25 / 기본 50 / 약세 25 **변화 없음**(발동 규칙 없음) · 확률가중 $32 · 밴드 $32~$121 재산정 안 함 · 29개 판정 변화 없음(진행 24 · 미판정 5).

**트리거 예상 방법 수정**: '구간(4Q~1H)'은 측정층에서 시작일로 읽혀 사건 없이 회차를 연다 → '선행 사건 + 확인 지연' 한 날짜로. T5 → **2026-10-26~11-06**(Semafor 10/22 "다음 주 가격 확정" + 8-K 4영업일) · T4 → **2026-12-01**(Vulcan LV-01 10/29 + 한 달) ~ 2027-1H. 두 트리거에 `check`(확인 방법) 필드 신설.

**새로 확인한 사실**: Apollo·Goldman 공동 주선, 최하위 약 8.3%·칩 담보 약 7.75%(Semafor 10/22) · 10-Q R65 부채 주석에 9/30 이후 신규 조달 언급 없음 · Amazon Leo 7/2 이후 발사 0회(396기 발사·4기 폐기), 1,000번째 위성 완성(10/8), Vulcan LV-01 10/29 목표 40기 · FCC 50% 이정표는 2026-06-05 **조건부 면제**(DA 26-553).

**10월호 정정 3건**: ① "은행대출 $100억 + IG 채권 $300억" 분할과 ② "5년 CDS 197.6bp" 는 귀속한 Semafor 10/07 원문에 없음 → 출처 미확인으로 강등 ③ 경쟁 표 "FCC 1,616기 기한(7/30) 미달" → 면제 명령 미반영이었음.

**미채택**: Gokhshtein "$83억 가격 확정"(10/22) — 출처 없음·본문("확정 중")과 불일치.

## 2026-10 (2회차, 2026-10-23 · 51일 공백 따라잡기 · CI 실행)

**확률**: 강세 20% → **25%** / 기본 50% → 50% / 약세 30% → **25%** — 사전 확약 규칙 1(3Q26 GW당 연매출 $100억 초과) 발동. 다른 규칙 발동 없음. 규칙 밖 조정 없음.

**적정가치**: 확률가중 $29 → **$32** (할인율 12.0% → **12.9%**: 무위험 4.2% 추정 → 미국 10년물 5.13% 실측, FRED 2026-10-21). 멀티플 교차검증 $53~80 → **$81~121**(2027 매출 LSEG 컨센서스 $1,100억 × P/S 10~15). 종합 밴드 $30~80 → **$32~121**, 중심 $55 → $66. 현재가 $144.75(10/22) 대비 −54%.

**시나리오 기준선 교체**: 2Q26 연환산 $313억 → **3Q26 연환산 $583억**. 20% 초과 변경 2칸 — 기본 AI 매출 130 → 160, 약세 AI 매출 30 → 40 (9월호의 GW당 $63억 실측이 분모 과소로 틀렸던 것을 정정).

**이정표**: 29개 전부 progress 첫 기록 — 진행 24 · 미판정 5(A-2032-1·B-2033-1·D-2027-1·E-2028-1·E-2027-4: 측정 불가 사유 기재) · 달성/미달 0. 조기 신호 4건(C-2027-2 GW당 $150.9억, C-2028-1 AI 영업흑자, D-2029-1 분기 순이익, D-2031-1 결손금 감소)은 '진행'에 둠.

**규칙 정의 확정 2건(state.definitions)**: ① GW당 연매출 = (SI 솔루션·인프라 매출 − 인수 첫 4분기 피인수 소프트웨어 매출) × 4 ÷ 기말 명판 GW. ② '달성(조기)' = 2개 분기 연속 충족.

**규칙 신설 제안 2건(미반영)**: Tesla 합병 확정 계약(신주 ≥ 현 주식수 50%) → 기본 −5/약세 +5 · 조달 금리 8% 초과 확정 → 약세 +5.

**트리거**: T1·T3·T5 예상 틀림(각각 3주·한 비행·2분기 빠름) — 예상 방법 수정 기록. T6 Tesla 합병 신설. 12개월 트리거 6개로 재작성.

**9월호 정정**: ① 기준가 $142.23 → 같은 사이트 현재 기록 $140.71(9/2), 기준선 유지 ② 수주잔고 $475억은 2Q 값 — 3Q $629.59억.

**9월호 미결 3건 중 해소**: 특수관계자 부채 → Valor 장비 리스(금리·만기는 여전히 미공시) / EchoStar → 선급 $856M, 종결 전 / 3Q 실적일·고객 집중도 → 10-Q 첫 공시 51.1%.

**새로 발견해 기준선에 반영한 사실**: Cursor GAAP 대가 $424.7억(표면 $600억) · 영업권 $484억 · 순이익 중 평가익 $5.61억(TBC)+세금환입 $3.9억 · Valor 금융 $129억 · 비취소 약정 2027 $255.7억 · 고객 집중 51.1% · $400억 조달 보도(7.75~8.3%) · Grain 800MHz 스펙트럼 · Flight 14 궤도 투입(V3 26기, 1회 배치 용량이 9월호 가정의 43%).

## 2026-09 (1회차, 최초 실행)

기준선 설정 회차. 비교 대상이 없으므로 "변화"는 없다. 다음 회차부터 이 항목 아래에 델타만 기록한다.

**설정된 기준선**
- 기준 주가 $142.23 (2026-09-02) / 시가총액 $1.93조
- 시나리오 확률: 강세 20% / 기본 50% / 약세 30%
- 확률가중 적정가치 $29 (DCF), 교차검증 밴드 $53~$80, 종합 밴드 $30~$80
- 이정표 29개 등록, 전부 `미판정`

**마스터 프롬프트 기준사실 대비 정정 3건**
1. 주가 $137(8/31) → $142.23(9/2)로 갱신
2. 부채·금융리스 $368억 → **$393.6억**(유동분 $25.25억 포함, 그중 특수관계자 $133.3억)
3. "CAPEX 계획 최대 $1,190억"은 회사 가이던스가 아닌 시장 추정치로 확인 → 공시 분기 CAPEX($183.7억)와 경영진 컴퓨트 목표(2027년 말 15GW)에서 역산하는 방식으로 대체

**본 회차에 새로 발견해 기준선에 반영한 사실**
- Cursor(Anysphere) $600억 전액 주식 인수 발표(2026-06-16, 3Q26 종결 예정) — 약 3.1% 희석 요인
- Google $9.2억/월(2026-10~2029-06) + Anthropic $12.5억/월(2026-05~2029-05) = 연 $260억 계약 매출, 총 계약잔액 약 $750억
- AI 부문 GW당 CAPEX 약 $396억 vs GW당 연매출 $63억 → 회수기간 6.3년 (경영진 주장 "1년 미만"과 상충)
- xAI 합병이 동일지배 하 기업결합으로 처리된 것으로 판단(추정) — 영업권 $116억에 그침, 인수가 $2,500억은 재무제표에 미검증
- Starship Flight 13(2026-07-24) 준궤도 성공, V3 위성 20기 실배치 — 단 궤도 투입·회수는 미달성
- 2026-08-06 1차 락업 해제(9억주 이상) 소화, 당일 +6%
