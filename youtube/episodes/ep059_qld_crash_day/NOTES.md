# ep059 QLD 하루 −10% 폭락 11번, 그때마다 물탔으면 지금 몇 배? — 1/5(화) 17:50 롱폼 (1/1 초안 드래프트 완료 · 사용자 OK 대기 · 전용 쇼츠 2편 비공개 업로드 · 큐 완료)

- 주제 승인: COMPETITORS.md 2026-12-28 절 추천(원래 공식 '하루 −10% 날 산 ○번' + 주인공 QLD).
- 숫자: `fetch.py`(네이버 해외 차트 API 일봉 → data/*.csv) → `calc.py` → data/result.json. data/*.csv · result.json은 다시 만들 수 있어 커밋 안 함.
- 기준: 실제 QLD 하루 −10% 이하 11번(2010-07-09 ~ 2026-12-24) → 기본 기준 그대로(대체 기준 안 씀).
- 결과(실제): 1년 뒤 플러스 QQQ · QLD · TQQQ 모두 9/9 · QLD 1년 평균 +105.5% · 3년 뒤 7/7 · 평균 +118.0% · 1년 안 최대 낙폭 −35.4%(2020-02-27).
- 반전(합성 1985-10 ~ 2010-07 · 나스닥100 × 2 · 비용 무시): 폭락일 58번 중 1년 뒤 플러스 25번 · 중앙값 −34.1% · 최저 −92.0% → 영상 후반 카드.
- 썸네일: `tools/thumb_ep059.py` → worknote/morning_1206/0116_QLD_초안/썸네일_A/B/C.jpg · 썸네일_비교.jpg
  - A 증거형: 'QLD −10% 폭락한 날' · 표 '그날 산 횟수 9번 / 1년 뒤 플러스 ?' (가림 = 9번)
  - B 한 방 공개형: 'QLD 하루에 −24%' + '이날 샀다면?' (공개 = 2020-03-16 −24.3% · 결말은 가림)
  - C 밝은 손그림(최소)형: 모눈종이 'QLD' · '폭락한 날 샀다면' · 2020.1~3.16 실제 손그림 + 폭락일 점 4개 → 1년 뒤 '?'
- 제목 1등: QLD 하루 −10% 폭락 날 산 사람들, 1년 뒤와 3년 뒤 (직접 다 돌려봄)
- 남은 일: 사용자 썸네일 선택 → 대본 · 드래프트.

## 12/28 사용자 확정
- 썸네일 확정: A(폭락할 때마다 물탄 사람, 지금 얼마? · 11번 | 지금 ?배) · B(QLD 하루에 −24% · 이날 샀다면? · 16년치 백테스트) · C(모눈종이 16년 실제 차트 · 폭락일 11점 · ?배) — tools/thumb_ep059.py
- 핵심 숫자: 하루 −10% 이하 11번(2010-07 ~ 2026-12-24) · 같은 금액씩 물탔다면 지금 ≈10.3배(달러 수익률 · 환율 · 세금 · 수수료 제외) · 2011년 한 번이 결과의 대부분(1천만 원 → 약 7.2억) → 영상 반전 · 2011 빼도 ≈4.1배
- 제목 1등: QLD 하루 −10% 폭락 11번, 그때마다 물탔으면 지금 몇 배? (16년 직접 돌려봄)
- 예비: ① QLD 물타기, 16년 동안 폭락할 때마다 샀다면 결과는? ② 무서울 때마다 QLD 샀다면, 16년 뒤 결과는? (11번 직접 돌려봄)

## 1/1 초안 (12/31 미국 종가 재계산 · 음성 없음)
- 재계산: 하루 −10% 이하 **11번 그대로**(12/24 이후 새 폭락일 없음) · 물타기 **≈10.3배 → ≈9.7배**(9.73 · QLD 12/24 77.81 → 12/31 73.58달러) · 2011 한 번 68.2배 = 63.7% · 1천만 원 → 약 6억 8천만 원 · 2011 빼면 3.9배
  - 진짜 낙폭(그때까지 최고 종가 기준): 2020 −51.7% · 2022 −63.8% · 2025 −42.3%(12/28 메모의 −41.8%는 2025.2.18 고점 기준) · 지금 10.6 꼭대기 대비 −27.0% · QQQ −12.8%
  - calc.py에 dca · drawdown 절 추가(result.json) · 썸네일 A/B/C 다시 생성(A 모자이크 속 값 9.7배 · C 차트 12/31까지) → worknote/morning_1206/0105_초안/
- episode.yaml: style wisdom · wis_big · 시각 콘셉트 '응급실 심전도 모니터'(engine/hfwis_ep059.py qd*) · 가이드 길이 5:40 · 숫자 장면 4곳 · 실사 배경 원음 제외 시간의 약 94%(숫자 장면 under 빼도 약 63%)
  - 훅 ① 0:00 썸네일 A + 2026.11 두 번 · −27% / 훅 ② 1:37~2:42 '함정' → 합성 1985~2010 58번 중 25번 · 진짜 낙폭 막대
- 원음 클립 5개 = 자리표시(clip_slots.py · googlevideo 다운로드 불가) — 링크 · 구간 후보(받은 뒤 받아쓰기로 확정):
  - Q1 CNBC 'Stocks halted for 15 minutes at open after S&P 500 drops 7%' https://www.youtube.com/watch?v=HPuN9RYin-M 0:00~0:18(2020.3 어느 날인지 확인) · 대안 https://www.youtube.com/watch?v=ktUpRZVIDNM
  - Q2 Channel 10 'On this day 15th April 2000 Wall Street stockmarket crash' https://www.youtube.com/watch?v=m2_4UQcThlU 0:00~0:18
  - Q3 CNBC 'Market sell-off: Stocks sink on hotter-than-expected CPI report'(2022.9.13) https://www.youtube.com/watch?v=c0p3VaNH8uY 0:00~0:16
  - Q4 CBS News 'S&P head details U.S. credit rating downgrade'(2011.8) https://www.youtube.com/watch?v=_2WjdtclQJI 0:00~0:16
  - Q5 Big Think 'Daniel Kahneman: Why We Make Bad Decisions About Money' https://www.youtube.com/watch?v=Kpev-Lb0EAg 손실 회피 구간(받은 뒤 확정)
  - (예비) 2025.4.2 관세 발표 NBC Montana https://www.youtube.com/watch?v=TVE3HyaBqIM
- 전용 쇼츠(shorts30/ep059_qld_crash_day.py · 예고편형 · Puck 1.12배): ① 4s44qSfud-0 '11번 물탔다면 지금 ?배' 2027-01-05 18:20 · ② 5fyGBGNMskw '닷컴 때 58번 중 ?번' 2027-01-06 21:20 (비공개 · publish_queue 등록 · 롱폼 링크는 롱폼 업로드 뒤 fix_links)
- 고정 댓글: tools/long_pin.py ASK['ep059_qld_crash_day'](되면 vs 안 되면 + 확인할 숫자)
- 롱폼 TTS 예상 요청 약 25건(19장면 · chunk 2 · 재녹음 여유 포함 30건 안쪽) — 사용자 OK 전 TTS · 렌더 · 업로드 금지
- 남은 일: 사용자 OK → 원음 클립 드라이브 → 자르기 · 자막 → SEC 경고 제목 원문 대조 → TTS · 렌더 · 비공개 업로드(D-2 = 1/3)
