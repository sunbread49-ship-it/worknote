# EP052 나이키 · 2분기 실적 뒤 체크리스트 (12/17 작성)

나이키 2분기(FY27 Q2, 2026.9~11) 실적은 **미국 12/17(목) 장 마감 뒤**(한국 12/18 새벽)에 나온다.
주가 반응이 담긴 첫 종가는 **미국 12/18(금) 종가 = 한국 12/19(토) 아침 6시 뒤**. 숫자 갱신은 이 종가로 한다.
지금 대본 숫자는 전부 **2026-12-16 종가 $33.59** 기준.

## ★ 12/19 진행 기록 (사용자 12/17 v4 · 새 쇼츠 승인 · 12/18 '그대로 ㄱㄱ')

- **12/18 줄은 사용자 제공 증권 앱 시세(장 마감)로 수동 추가**: 원본 CSV(github alm0421)는 12/17 $34.01까지 → `2026-12-18,33.02,33.45,31.71,31.75,31.75,73806062,0,0` 를 직접 붙임(종가 31.75 · −2.26 · −6.65% · 52주 최저)
- 나스닥 FRED NASDAQCOM 재다운로드는 403(Access Denied) → 기존 파일(마지막 2026-12-16) 그대로 · `nasdaq_since_peak` +46.8% 유지
- calc.py 결과: −81.1% → **−82.1%** · 946만 → 894만(배당 재투자 991만) · 2026년 −50.2% · 본전 5.6배(+459.1%) · 최저 = 12/18 $31.75 → 제목 · 쇼츠 배너 · upload_s30 TITLES · 썸네일(A · D) '-81%' → '-82%'
- 실적(FY27 2분기 · 나이키 보도자료 investors.nike.com 2026.12.17): 매출 110.2억 달러(−11%) · 희석 EPS 0.37달러(전년 0.53) · 순이익 5.43억 달러(−31%) · 중화권 −29% · 북미 −8% · EMEA −12% · 조던 −13% · 컨버스 −27% · 스포츠 퍼포먼스 약 −1% · 총이익률 40.8%(+20bp) · 연간 전망 유지
- 23번 채움 · 24번 ① 카드 sub → '스포츠 퍼포먼스 약 −1%로 버팀(2026.9~11)'

순서: ① 실적 사실 확인 → ② 주가 데이터 갱신 · calc.py → ③ 롱폼 숫자 · 23번 장면 채우기 → ④ 쇼츠 숫자 → ⑤ draft 검수 → ⑥ 녹음 · 렌더 → ⑦ 옛 쇼츠 교체

---

## ① 실적 사실 확인 (출처 2곳 이상)

- [ ] 매출(1년 전 대비 %) · 회사 예상 · 시장 예상 대비
- [ ] 주당순이익(EPS) · 시장 예상 대비
- [ ] 중화권 매출(%) — 1분기 −26%와 비교
- [ ] 러닝 · 퍼포먼스 — 1분기 '한 자릿수 후반 증가'가 이어졌는지
- [ ] 다음 분기(3분기) 전망 · 관세 비용 언급
- [ ] 12/18(미국) 하루 주가 등락 % (calc.py `worst_days` · `best_days` 에도 들어감)
- 출처 후보: 나이키 보도자료(investors.nike.com · 2026.12.17) · CNBC · Reuters · Bloomberg
- [ ] `episode.yaml` 22번째 줄 근처 주석('※ 2분기(FY27 Q2) 실적: …') 아래에 확인한 숫자와 출처 · 날짜를 적는다

## ② 주가 데이터 갱신 · calc.py

```bash
cd /home/user/yt/youtube/episodes/ep052_nike_minus80
curl -sSf https://raw.githubusercontent.com/alm0421/alm0421/main/data/prices/NKE.csv -o data/NKE.csv     # 12/18 종가가 들어왔는지 tail 로 확인
curl -sSf "https://fred.stlouisfed.org/graph/fredgraph.csv?id=NASDAQCOM" -o data/NASDAQCOM.csv           # 열 이름은 calc.py 가 다시 붙임
tail -2 data/NKE.csv data/NASDAQCOM.csv
cp data/result.json /tmp/result_1216.json && python3 calc.py && diff <(python3 -m json.tool /tmp/result_1216.json) <(python3 -m json.tool data/result.json)
```

- calc.py 는 손댈 곳 없음(마지막 날짜 = CSV 마지막 줄). 갱신 뒤 머리 주석 4번째 줄 '※ 12/17 본 렌더 전 12/16 종가로…'만 새 날짜로 고친다.
- 바뀌는 값(result.json): `last_date` · `last` · `now.dd`(−81.1) · `now.peak_5000`(946) · `now.peak_5000_div`(1,049) · `now.ytd`(−47.3)
  · `now.low` · `now.low_d`(최저가 $32.92 · 2026-11-20 — 실적 뒤 더 내려가면 바뀜) · `hit2022_now`(2,021) · `dca.now`(2,469) · `dca.pct`(−38.3) · `dca.need_up`(62.0)
  · `nasdaq_since_peak`(46.8) · `worst_days` / `best_days`(12/18 하루가 들어올 수 있음)
- 본전까지 배수 = 177.51 / 새 종가 (지금 5.3배 · +428.5%)

## ③ 롱폼 `episode.yaml` 고칠 곳

검색어로 찾기: `grep -n "81\.1\|946\|12\.16\|12월 16일\|4\.2년\|5\.3배" episode.yaml`

| 장면 | 자리 | 지금 값 |
|---|---|---|
| 맨 위 주석 | '★ 12/17 본 녹음 전 갱신' 줄 · '바뀐 숫자' 줄 | 12/16 · $33.59 기준 기록 → 새 날짜로 한 줄 추가 |
| 01 훅 | `src_tr` · shots[0] `head` '2021.11.5 꼭대기 → 2026.12.16' · `big: -81.1` · 내레이션 '나이키 -81.1%' | −81.1 · 12.16 |
| 13 차트(nkchart) | `src_tr` '$33.59' · `end: '2026-12-16'` · `d1: '2026.12.16'` · results `date: '2026-12-16'` · `text: '946만'` · 내레이션 '946만 원 · 본전까지 5.3배' | 946만 · 5.3배 |
| 23 2분기 실적 | 아래 '23번 채우기' | `[발표 뒤 채움]` 세 곳 |
| 25 엔딩 레이스 | `src_tr` '2026.12.16 기준' · lanes[3] `pct: '−81.1%'` · `yrs: 4.2` · `label: '4.2년째 · ?'` · 내레이션 '4.2년째' | 4.2년은 2022.9.30부터라 1/14 공개 때도 4.3년 미만 → 그대로 둬도 됨 |
| outro | `disclaimer` '2026년 12월 16일 기준' | 새 날짜 |
| tts 읽기 사전 | `946만: 구백사십육만` | 숫자가 바뀌면 새 숫자로 |
| 제목 | `title` · `thumbnail.title` '나이키 -81%' | −80%대 초반이 아니면(예: −78%) 제목 · 썸네일 A 숫자도 결정 필요 → 사용자 확인 |

### 23번 채우기 (`# ── 23 2분기(FY27 Q2) 실적 자리` 아래)

- `src_tr`: `'자료: [실적 발표 뒤 채움 · …]'` → `'자료: 나이키 보도자료 2026.12.17 · CNBC · Reuters 2026.12.18 / 사진: 엘리엇 힐 · 보도 사진'`
- shots[0] `head`: `'[발표 뒤 채움] 매출 · 이익 · 중국'` → 한 줄 요약(예: '매출 +○% · 중국 −○%')
- shots[0] `big_txt: '?'` → 다음 날 주가 등락(예: '+8.4%' 또는 '−6.1%') · `col` 을 grn / red 로
- shots[0] `sub`: `'[다음 날 주가 반응 · 발표 뒤 채움]'` → '12/18 하루 주가 · 다음 분기 전망 ○○'
- 내레이션: `[발표 뒤 채움 · 매출, 이익, 중국, 다음 날 주가 한두 문장]` → 두 문장 이내(되면/안 되면 24번으로 자연스럽게 넘어가게)
- 필요하면 24번 '되면 / 안 되면' 카드 sub(‘퍼포먼스 매출 한 자릿수 후반 증가(2026.6~8)’)를 2분기 숫자로 바꿀지 판단

## ④ 쇼츠 `shorts30/ep052.py` 숫자 (12/16 기준)

| 쇼츠 | 자리 | 지금 값 | 갱신 |
|---|---|---|---|
| ① NBA가 쫓아낸 신발 | 없음(1984~85 역사 숫자뿐: −75.2% · 300만 · 1억 2,600만 달러) | — | 안 바꿈 |
| ② 범인은 넷 | 첫 줄 say · subs '지금 946만 원' · vis `label` '→ 2026.12.16' · `big` '946만' · `count: 946` · `sub` '-81.1%' | 946만 · −81.1% · 12.16 | 바꿈 |
| ② | 끝에서 두 번째 vs `b` '네 번째 · 2022년부터 4.2년째' · `text` '-81.1%' | 4.2년 · −81.1% | −81.1만 |
| ② | list `title` '나이키 -81% 범인' · 배너 '나이키 -81%, 범인은 넷' | −81% | 반올림이 바뀌면 |
| ③ 광고는 이겼는데 | say '꼭대기 대비 마이너스 81.1%' · subs '마이너스 81.1%.' · vis `label` '→ 2026.12.16' · `big` '-81.1%' · `count: -81.1` | −81.1% · 12.16 | 바꿈 |
| ③ | 배너 '광고는 이겼는데 주가는 -81%' | −81% | 반올림이 바뀌면 |
| 공통 | `hl=(...)` 의 '-81.1%' · '946만' · 파일 맨 위 docstring 숫자 줄 | | 같이 |
| 업로드 제목 | `tools/upload_s30.py` TITLES['ep052_nike_minus80'] 2 · 3 의 '-81%' | −81% | 반올림이 바뀌면 |

바뀌지 않는 숫자: 7,791만 vs 766만(2026.6.24 기준) · 15억 달러(2025.9 추산) · 1984/1993/1998 회복 4.4 · 1.6 · 5.5년.

## ⑤ draft 검수

```bash
cd /home/user/yt/youtube
python3 render.py episodes/ep052_nike_minus80 --draft && python3 episodes/ep052_nike_minus80/draft_extra.py   # → out/ep052_nike_minus80/draft.pdf
for n in 1 2 3; do python3 shorts30/ep052.py $n --draft; done                                                   # → out/ep052_nike_minus80/shorts30/s{1,2,3}/draft_sheet.jpg
```
- 확인: 배너가 답을 미리 말하지 않는지 · 사진 과확대 · 글자 겹침 · 23번에 '[발표 뒤' 글자가 남지 않았는지(`grep -n "발표 뒤 채움" episode.yaml` → 0줄)

## ⑥ 녹음 · 렌더 (사용자 OK 뒤)

- 롱폼: `python3 render.py episodes/ep052_nike_minus80` (episode.yaml tts 설정 그대로 · 디스크 1GB 아래면 멈춤)
- 쇼츠: `for n in 1 2 3; do python3 shorts30/ep052.py $n; done` → `out/ep052_nike_minus80/shorts30/s{n}/short.mp4` · 길이 28~31초 확인
- 롱폼 예약 업로드는 기존 절차(1/14(목) 17:50)

## ⑦ 옛 쇼츠 3편 교체 (비공개 예약 · 같은 슬롯)

| 번호 | 옛 영상 | 슬롯 | 새 제목(upload_s30 TITLES) |
|---|---|---|---|
| s30_1 | USlJAIp19F8 | 2027-01-14 18:20 | NBA가 경기에서 쫓아낸 신발, 나이키를 살렸다? |
| s30_2 | CLe00A-crkI | 2027-01-14 21:20 | 나이키 -81%, 범인은 넷 |
| s30_3 | N3SrjEBXuaI | 2027-01-15 12:20 | 광고는 10배 이겼는데, 나이키 주가는 -81%? |

도구: `tools/replace_s30.py` (12/17 새로 만듦 · 예전 손 스크립트 replace_s3.py 를 일반화)
- 기존 `tools/replace_long.py` 는 롱폼 전용, `tools/upload_s30.py` 는 uploads.json 에 `s30_N` 이 있으면 '이미 올림'으로 건너뛰어 교체가 안 됨.
- replace_s30.py 가 하는 일(편마다): 옛 영상이 아직 비공개인지 확인 → 새 short.mp4 업로드(옛 영상에 publishAt 이 있으면 같은 시각) → uploads.json 옛 기록을 `s30_N_v1`(deleted)로 · 새 기록 `s30_N` → publish_queue 옛 항목 `done='replaced …'` · 새 항목 같은 시각 → 옛 영상 삭제
- 안전장치: short.mp4 가 `shorts30/ep052.py` 보다 오래되면(= 옛 렌더) 멈춤. 지금 out/ 에 있는 short.mp4 3개는 **옛 12/15 렌더**라 그대로는 안 올라감.

```bash
cd /home/user/yt/youtube
python3 tools/replace_s30.py ep052_nike_minus80 --dry                                  # 계획만 출력 · API 안 부름
python3 tools/replace_s30.py ep052_nike_minus80 --note "12/17 v4 새 대본(실적 반영)"   # 실제 교체
python3 tools/publish_queue.py list | grep ep052                                       # 큐 확인
```
- 롱폼 업로드 뒤: `python3 -c "import sys; sys.path.insert(0,'tools'); import upload_s30 as S; S.fix_links('ep052_nike_minus80','stock','<롱폼 id>')"` 로 쇼츠 설명란에 롱폼 링크
- 커밋: uploads.json · publish_queue.json 은 커밋(영상 · .whl · out/render_queue.txt · out/channel_stats_stock.tsv 는 빼기)
