# HF 템플릿 목록 (wisdom 스타일 · `style: wisdom` 편에서 `type: hf` + `template:`)

공통 규칙
- 시간 지정: 목록 항목은 `'on': 문장번호, offset: 초` → 엔진이 T로 바꿈. 단일 시각은 `at_<이름>: [문장, 초]` → `<이름>` 값.
- 공통 키: `bg`(흐린 바탕 사진) · `bw: true`(바탕 흑백, 12/12) · `src_tr`(오른쪽 위 작은 출처, 12/12 벤치마킹 9번) · `wash`(장면 색 한 겹, 벤치마킹 8번 이후엔 되도록 안 씀)
  · `assets`(장면 안에서 쓰는 사진 파일) · `clips`(실제 영상 클립 겹치기: `{file, box:[x,y,w,h], on, offset, hide:[문장,초], label}`) · `kicker` · `title` · `concl` + `at_n`
- 색 원칙(벤치마킹 8번): 바탕 흑백 · 어두운 색 · 종이색, 강조는 빨강(PEN #E8362B) · 노랑(#F5C542) 두 가지만.
- 기법만 빌린다. 참고 영상의 배치 · 그래픽 · 문구는 복제하지 않는다.

## 1. 12/12 벤치마킹 템플릿 (engine/hfwis_ep048.py)

| 이름 | 쓰임 | 필요한 입력 | 예시 yaml 한 줄 |
|---|---|---|---|
| `wman` | 인물 한 사람 3단 구성. ① 현장 클립 + 달력 빨간 동그라미 + 휴대폰 뉴스 알림 → ② **흑백 스포트라이트**(빨간 사선으로 화면 나눔, 핵심어 순간 컬러로) + **인용 타자 효과**(영어 원문 이탤릭 세리프 한 글자씩 → 핵심어 빨간 밑줄 → 한국어 번역, 핵심어 빨강 · 이름 · 직함 · 날짜 라벨) → ③ 그 뒤 지수 차트(붉은 음영 구간 + % 라벨 · 결과 도장) | `quote{img\|initial, name, role, date, where, quote, key, ko, ko_key, src, qfs?, doc?}` · `chart_spec{file, start, end, d0, d1, shade:[[시작, 끝, 라벨?]], extra?, shade_on?}` · `cal:[y,m,d]` · `alert{when,title,body,outlet}` · `where` · `head` · `res_text/res_col` · `at_card/at_chart/at_res` · `clips` | `template: wman`, `quote: {img: wf_dimon.jpg, name: 제이미 다이먼, role: JP모건 CEO, date: '2022.6.1', quote: 'That hurricane is…', key: hurricane, ko: '그 허리케인이…', ko_key: 허리케인, src: 'Bloomberg 2022.6.1'}` |
| `wman` + `quote.doc` | 원문이 **기사 제목**일 때: ②단계가 베이지 종이 카드 + 노란 형광펜으로 바뀜(언론사 · 날짜 표기) | `quote.doc: '언론사 · 날짜 · 기사 제목'` | `quote: {doc: 'CNBC · 2021.11.24 · 기사 제목', quote: 'Cathie Wood says…', key: 'quadruple…'}` |
| `wdoc` | **종이 문서 카드**: 보고서 · 기사 · 조사 결과를 베이지 카드로. 노란 형광펜 → 빨간 펜 밑줄 → 결과 꼬리표 도장. 신문사 · 출처 칸 필수 | `cards[{outlet, date, head, hl?, pen?, sub?, tag?, tag_col?, x, y, w, rot, fs?, on, offset}]` · `title` | `- {outlet: 블룸버그 조사, date: '2022.12.1', head: "1999년 이후 첫 '하락' 전망", pen: "'하락' 전망", tag: '나스닥 +43.4%', tag_col: yel, x: 1000, 'y': 220, 'on': 2}` |
| `wboard` | **보드형 정리**: 어두운 종이 보드 + 폴라로이드 인물 사진(흑백, `colorize`로 컬러) + 기사 쪽지 + 빨간 핀 번호 + 결과 꼬리표 · 아래 질문 한 줄 | `people[{img\|initial, name, cap, x, y, w, rot, pin, tag?, tag_col?, on, offset}]` · `notes[{kick, text, key, x, y, w, rot, on, offset}]` · `q` · `q_key` · `at_qt` · `at_colorize` | `- {img: wf_buffett.jpg, name: 워런 버핏, cap: '2021.2 · 미국', x: 1370, 'y': 205, w: 200, pin: 6, tag: '+78.8%', 'on': 3}` |
| `wlineup` | **진영 라인업**: 사선 패널(사진 · 이니셜 · 숫자 글자)을 한 줄로, 빨간 사선 구분 · 입장 라벨(낙관/신중/비관) · 해당 그룹만 컬러로 차례차례 | `panels[{img\|text\|initial, name, sub, group, on, offset}]` · `groups[{name, label, col, x, w}]` · `events[{group, on, offset}]` · `top` · `h` · `xfs` | `events: [{group: bear, 'on': 2}, {group: bull, 'on': 3}]` |
| `wstrip` | 가로 눈금 위 칩(연도 · 은행) 꽂기 · 가운데 과녁 띠(±5%) · 띠 안 칩만 빛남 · 집계 | `lo, hi, ticks, rows[{label, chips[{t, val, col}], on, offset}]` · `band:[a,b,라벨]` · `at_hit` · `tally` | `band: [-5, 5, '과녁 · 전망 ±5%']` |
| `wcall` | 그해 성적표: 0선 위아래 세로 막대(전망 · 실제) + 종이 헤드라인 카드 + 도장 | `bars[{name, sub, val, col, on, offset}]` · `news{kick,text,sub,x,y,w,on,offset}` · `stamp` · `at_st` | `bars: [{name: 전망, val: 3.9, col: yel, 'on': 2}]` |
| `wperson` | (구판 · `wman` 이전) 인용 카드 + 그 뒤 지수 선 차트 한 장면 | `quote{…}` · `chart_spec{…}` · `at_card/at_chart/at_res` | `template: wperson` |
| `wquote` | 인용 카드 여러 장 차례로(사진 · 이름 · 원문 · 번역 · 결과) | `cards[{img\|initial, name, role, date, quote, ko, src, res, on, offset}]` | `template: wquote` |

벤치마킹 9항목 ↔ 템플릿
1 실제 현장 영상 = 모든 템플릿 공통 `clips`(wman ①단계는 왼쪽 큰 액자 1060×596 자리) · 2 흑백 + 한 사람 컬러 · 빨간 사선 = `wman` ②, `wlineup` · 3 인용 타자 = `wman` ②
· 4 종이 문서 = `wdoc`, `wman`(doc) · 5 보드 = `wboard` · 6 진영 라인업 = `wlineup` · 7 달력 · 알림 · 붉은 음영 = `wman`(cal · alert · shade) · 8 색 = `bw: true` + 빨강 · 노랑 · 9 출처 = `src_tr`

## 2. 자주 쓰는 기존 hfwis 템플릿 (짧게)

| 이름 | 파일 | 쓰임 | 예시 yaml 한 줄 |
|---|---|---|---|
| `wphoto` | hfwis.py | 흰 테두리 사진 액자 + 큰 연도 · 라벨 · 도장, 다음 사진이 밀고 들어옴(인트로) | `shots: [{img: ev_wallst.jpg, year: '12월', label: '…', 'on': 1}]` |
| `wnum` | hfwis.py | 큰 숫자 하나씩 바뀜(라벨 · 숫자 · 보조줄) | `items: [{label: '…', num: '7,555', sub: '…', 'on': 1}]` |
| `wbars` | hfwis.py | 그룹별 막대 비교(%) | `items: [{grp: 0, name: S&P500, pct: 13.6, 'on': 2}]` |
| `wline` | hfwis.py | 선 차트(시계열 · engine/data.py 시리즈 이름) | `series: '<data.py 시리즈 이름>', start: '2022-01-01', end: '2022-12-31'` |
| `wcompare` | hfwis.py | 좌우 두 줄 비교표(A vs B) | `head_a: 전망, head_b: 실제, rows: [{a: '…', b: '…', 'on': 2}]` |
| `wchips` | hfwis.py | 칩(키워드 · 숫자) 여러 개 차례로 | `chips: [{text: '…', sub: '…', 'on': 1}]` |
| `wcal` | hfwis_ep045.py | 달력 + 날짜 표시 | `template: wcal` |
| `wtrio` · `wpodium` · `wreasons` · `wstreak` | hfwis_ep046.py | 세 칸 비교 · 시상대 · 이유 목록 · 연속 기록 | `template: wreasons` |
| `wtank` · `wtower` · `wjars` | hfwis_ep047.py | 돈 탱크 · 쌓이는 탑 · 항아리(누적 금액 비교) | `template: wtank` |
