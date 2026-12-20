# Changelog — 지난달 대비 변화만 누적

1~51회차(2026-09 ~ 2026-12-17-event) 기록은 `reports/changelog_archive.md` 에 있다(1~11회차는 2026-12-09-event, 12~26회차는 2026-12-13-event, 27~39회차는 2026-12-16-event, 40~48회차는 2026-12-19-event, 49~51회차는 2026-12-20-event 가 옮김, 내용 불변).

## 2026-12-20-event (54회차, 사건·증분 · SpaceX 의 BEAD 취소 주장 · 상원 13명 서한 · CI 실행)

**사건**: NTIA 는 11/23 보조금을 받지 않는 저궤도 사업자용 BEAD 모델 계약을 게시했다. 상원 민주당 13명은 12/17 서한에서 이 계약이 재무 보고·감사·불이행 벌칙을 뺐다며 질문 14개를 보냈고, 답변 기한은 2027-01-04 다. SpaceX 는 12/18 답신에서 보조금을 포기해 '$6억 넘게' 아낀다고 했고, BEAD 는 취소돼야 한다고 썼다(1쪽 사본). 40만 지점은 보도 숫자다. EDGAR 최신 공시는 여전히 12/11 Form 4 다 (출처: [NTIA 11/23](https://broadbandusa.ntia.gov/waivers-policies/BEAD_Model_Zero_Outlay_Agreement) · [상원 서한 12/17](https://www.commerce.senate.gov/wp-content/uploads/2026/12/Letter-to-DOC-NTIA-on-SpaceX.pdf) · [SpaceX 서한 1쪽 사본](https://www.tesla-mag.com/wp-content/uploads/2026/12/lettre-spacex-bead-18-decembre-2026.jpg) · [TeslaNorth 12/19](https://teslanorth.com/2026/12/19/spacex-starlink-rural-broadband-subsidies-bead-response/)).

**판단층**: 보조금이 없어 매출·현금·주식수 입력이 없다. 이 제도를 조건으로 둔 이정표·확률 규칙도 없다. 그래서 **T24 를 '대기'로 신설**했다(확인점 2027-01-06). T3 Flight 16 은 발사 전이고 확인점 12/23 은 그대로다. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $154.00(12/18 종가 — 그 뒤 주말) · 중심 대비 −56%. 12/18 거래량은 383,641,749 로 사후 수정됐다(종가 불변).

**미게시 회차·보관**: 같은 id 의 앞선 실행이 다룬 BEAD 사실을 원문으로 다시 확인해 채택했다. 나머지 4회차는 추가 채택이 없다. 관제실 데이터 예산에 대비해 49~51회차 기록을 `changelog_archive.md` 로 옮겼다.

## 2026-12-19-event-r2 (53회차, 사건·증분 · CEO '매월 추가 출연' 발언 · Flight 16 일정 재울림 · CI 실행)

**사건**: CEO 가 12/17 X 에 'SpaceX 와 내가 계좌가 활성화되는 대로 매월 추가 주식을 출연한다'고 적었다(Yahoo Finance 12/18 인용 — 발언, 판단 근거 아님). 회사 몫은 신주인데 발행 공시는 아직 없다. EDGAR 최신 공시는 여전히 12/11 Form 4 다. Flight 16 목표 보도는 12/16 회차가 기록한 일정의 재울림이다. LL2 는 'Go for Launch' · NET 12/20 21:00 UTC · 두 단 모두 캐치 시도 그대로다 (출처: [Yahoo Finance 12/18](https://finance.yahoo.com/markets/stocks/articles/musk-spacex-donate-incremental-shares-173657525.html) · [LL2 Flight 16](https://ll.thespacedevs.com/2.3.0/launches/82873f6f-dc68-46bd-a3cb-456a3871ed27/) · [EDGAR submissions](https://data.sec.gov/submissions/CIK0001181412.json)).

**판단층**: 발언은 후보 표에만 올렸다. 감시관의 T2 연결은 틀렸다(12/8 해제 물량이 아니다). 주식수 135.81억주 그대로. T3 확인점 12/23 유지. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $152.41 → $154.00(12/18 종가, +1.04%) → 시가총액 $2,091십억 · 중심 대비 −56% · AI 내재가치 $1,549십억. 12/18 거래량 383,840,493 은 해제 전 20일 평균의 약 4.26배다. 면제 효력일·만기일이 겹쳐 귀속하지 않는다.

**미게시 회차**: 12/18 사본의 락업 면제 후속(CEO 발언·효력일 가격)을 채택했다. 나머지 4회차는 추가 채택이 없다.

## 2026-12-19-event (52회차, 사건·증분 · FCC 위성 시장 접근 상호주의 제안 채택 · 미게시 12/18 이어받기 · CI 실행)

**사건**: FCC 가 12/17 공개회의에서 위성 시장 접근 상호주의 NPRM(GN Docket 26-48)을 채택했다(보도: FCC 26-89, 3명 전원 찬성). 채택본은 아직 게시 전이고, 11/24 초안은 상호주의 추정의 유지·폐지·수정과 '같은 제약을 거는' 방안에 의견을 묻는다. 나라 이름은 주로 EU·캐나다이고 중국·인도는 USTR 지적으로 한 번 나온다. Starlink 의 인도 상용 개시는 미승인이다 — 상용 주파수 배정이 보류돼 있고 12/17 시험 주파수를 신청했다(PTI). 게시되지 못한 12/18 회차의 두 사건도 원문으로 다시 확인했다: CEO 락업 일부 면제(Trump Account 출연, 12/18 효력)와 Grok 부당 사망 소송(텍사스 북부 연방지법). EDGAR 최신 공시는 여전히 12/11 Form 4 다 (출처: [연방관보 91 FR 83024](https://thefederalregister.org/documents/2026-25605/sunshine-act-meetings-open-commission-meeting-thursday-december-17-2026) · [GSM Global News 12/17](https://gsmglobalnews.com/article/d20261217-rt1325-fccsat1.html) · [FCC 초안 DOC-427537A1](https://docs.fcc.gov/public/attachments/DOC-427537A1.txt) · [Business Today 12/17](https://www.businesstoday.in/technology/news/story/starlink-moves-closer-to-india-launch-seeks-spectrum-to-test-locally-made-satellite-terminals-report-573886-2026-12-17) · [SpaceX 보도자료 12/16](https://www.prnewswire.com/news-releases/spacex-announces-lock-up-waiver-for-elon-musks-contribution-of-class-a-shares-to-trump-accounts-302970153.html) · [CNBC 12/17](https://www.cnbc.com/2026/12/17/musk-spacexsi-gambling-suicide-lawsuit.html)).

**판단층**: T20 '대기' → **'부분 확인'**(다음 확인점 채택본·의견 마감일, 2027-01-08 추정). 제안은 규칙이 아니라 입력이 없다. T2 에 락업 면제를 기록했다(대기, 판정 1/9). T23(Grok 대화 출력 피해 소송) 신설. 주식수 135.81억주 그대로. 확률 30/50/20 · $36 · 밴드 $36~$121 · 중심 $68 · 이정표 29개 **변화 없음**. 기준가 $147.21 → $152.41(12/17 종가, +3.53%) → 시가총액 $2,070십억 · 중심 대비 −55% · AI 내재가치 $1,528십억.

**미게시 회차·보관**: 12/18 의 두 사건을 채택했고 12/17 r2·12/12 의 확인점(T20)을 닫았다. 관제실 데이터 예산에 대비해 40~48회차 기록을 `changelog_archive.md` 로 옮겼다.
