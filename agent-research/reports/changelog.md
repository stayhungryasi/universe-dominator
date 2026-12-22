# Changelog — 지난달 대비 변화만 누적

1~54회차(2026-09 ~ 2026-12-21-event) 기록은 `reports/changelog_archive.md` 에 있다(1~11회차는 2026-12-09-event, 12~26회차는 2026-12-13-event, 27~39회차는 2026-12-16-event, 40~48회차는 2026-12-19-event, 49~52회차는 2026-12-21-event, 53회차는 2026-12-22-event, 54회차는 2026-12-22-event-r2 가 옮김, 내용 불변).

## 2026-12-22-event-r2 (56회차, 사건·증분 · Grok 부당 사망 소송 보도 재울림 · CI 실행)

**사건**: 'Musk, SpaceX sued over claims Grok AI encouraged gambling, suicide' 보도는 52회차가 만든 T23(Webb 유족 부당 사망 소송)의 재울림이다. 새로 적은 것은 식별 정보다. 사건명은 'Crum et al. v. X.AI Corp. et al.', 사건번호는 텍사스 북부 연방지법 7:26-cv-00151 이다. 둘 다 보도값이고 법원 기록으로는 대조하지 못했다. 법원 기록 보관소의 소장 PDF 는 48쪽이고, 목차에 텍사스 형법 22.08조(자살 방조) 근거의 청구 항목이 있다. Reuters 에 따르면 회사는 답하지 않았다 (출처: [IBTimes UK 12/18](https://www.ibtimes.co.uk/grok-wrongful-death-lawsuit-elon-musk-spacex-face-familys-claims-over-ai-safety-1839612) · [RECAP 소장 PDF](https://storage.courtlistener.com/recap/gov.uscourts.txnd.432479/gov.uscourts.txnd.432479.1.0.pdf) · [Reuters 12/18](https://cyprus-mail.com/2026/12/18/musk-spacex-sued-over-claims-groks-advice-pushed-a-man-into-gambling-debt-suicide) · [Bloomberg 12/17](https://news.bgov.com/ip-law/musks-grok-accused-in-suit-of-coaching-users-betting-suicide)).

**판단층**: 청구 금액·법원 판단·소송 8-K 가 모두 없다. T23 '대기' 유지. Flight 16 Ship 43 결과도 아직 없다 — T3 확인점 12/24(KST). 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $151.77(12/21 종가 그대로 — 12/22 정규장 전) · 중심 대비 −55%. 12/21 거래량은 97,431,743 으로 사후 수정됐다(종가 불변).

**미게시 회차·보관**: 12/18 사본의 Grok 소송 몫에서 Reuters 원문의 피고 표기와 회사 무응답을 채택했다. 나머지 4개 회차는 추가 채택이 없다. 관제실 데이터 예산에 대비해 54회차 기록을 `changelog_archive.md` 로 옮겼다.

## 2026-12-22-event (55회차, 사건·증분 · CEO 증여 Form 4 · 회사 Trump Account 배분 · Flight 16 발사·부스터 포획 · CI 실행)

**사건**: CEO 가 12/18 SpaceX Class A 10,000,000주를 증여했다(Form 4 코드 G · 가격 $0 · 거래 후 신탁 보유 832,091,670주). 각주는 Trump Account 증여를 위한 자선 증여라고 적는다. 회사는 12/21 IR 에서 920만 계좌마다 회사 1주와 CEO 1주를 넣었다고 밝혔다. Flight 16 은 12/21 21:13 UTC 에 발사됐다. 부스터 23 은 발사탑에 잡혔고 위성 배치도 끝났다. Ship 43 결과는 아직 없다 (출처: [Form 4](https://www.sec.gov/Archives/edgar/data/1181412/000110465926139807/xslF345X06/tm2632362-1_4seq1.xml) · [SpaceX IR 12/21](https://ir.spacex.com/updates/releases-details/2026/SpaceX-Shares-Now-in-the-Hands-of-9-2-Million-American-Children-2026-uB7Rhg_vGQ/default.aspx) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/)).

**판단층**: 증여는 기존 주식의 이전이라 주식수 135.81억주는 그대로다. 회사 몫이 신주라도 약 920만주(약 0.07%)이고, 발행 공시는 아직 없다. B-2027-1 궤도 투입은 2회에서 3회가 됐다. 2026 비행 참고값은 4회에서 5회가 됐다. T3 확인점 12/24(KST) 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 판정 **변화 없음**. 기준가 $154.00 → $151.77(12/21 종가, −1.45%) → 시가총액 $2,061십억 · 중심 대비 −55% · AI 내재가치 $1,519십억.

**미게시 회차·보관**: 12/21 r2 사본의 취소 원인(지상 추진제 계통 누출)을 CNBC 원문으로 채택했다. 같은 id 의 앞선 12/22 실행은 verify_list 에 kpi_history 8칸이 빠져 막혔다. 이번에는 8칸을 올렸다. 관제실 데이터 예산에 대비해 53회차 기록을 보관본으로 옮겼다. 화면에 실리는 긴 칸 10곳도 줄였다(원문은 화면 밖 칸에 그대로).
