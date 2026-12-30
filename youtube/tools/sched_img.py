"""업로드 일정표 이미지 (롱폼만 · 12/9 사용자 규칙) → morning_1206/업로드일정_<시작>_<끝>.png
rows 를 고쳐 다시 실행"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
F = str(ROOT / "assets/fonts/Pretendard-%s.otf")
def f(w, s): return ImageFont.truetype(F % w, s)
TODAY = "12/18"
TITLE, OUT = "업로드 일정 · 12/21 ~ 1/21", "/home/user/worknote/morning_1206/업로드일정_1221_0121.png"
# (날짜, 요일, 주식 칸, 지식 칸) · 칸 = (시각, 제목, 상태) 또는 None
rows = [
    ("12/21", "월", ("17:50", "코스피 +2% 반등한 날 5천만 원 넣은 사람들, 1년 뒤", "ok"), ("17:50", "제야의 종은 왜 33번 칠까? 원래는 새벽 4시 종이었다", "ok")),
    ("12/24", "목", ("17:50", "배당락 전날 사서 배당 받고 다음 날 팔면, 남을까?", "ok"), ("17:50", "산타가 하룻밤에 전 세계를 돌려면? 진짜로 계산해 봤더니", "ok")),
    ("12/28", "월", ("17:50", "올해 1등 업종 산 사람 vs 꼴찌 산 사람, 16년 뒤", "ok"), ("17:50", "정전기 '딱' 3만 5천 볼트, 그런데 왜 안 죽을까?", "ok")),
    ("12/31", "목", ("17:50", "버핏 · 다이먼 · 버리의 한마디, 그 뒤 나스닥은 어떻게 됐을까?", "ok"), ("17:50", "레고, 망한 목수의 나무 장난감 가게가 세계 1위가 되기까지", "ok")),
    ("1/4", "월", ("17:50", "새해 첫 주 폭락한 해, 5천만 원 넣은 사람들의 결말", "ok"), ("17:50", "1월 1일, 원래는 사흘 쉬었다? 사라진 신정 연휴의 비밀", "ok")),
    ("1/7", "목", ("17:50", "오라클 -70%, 지금 사면? 과거 2번의 결말", "ok"), ("17:50", "불닭볶음면 회사, 원래는 망하기 직전이었다?", "ok")),
    ("1/11", "월", ("17:50", "넷플릭스 -54%, 지금 사면? 반토막 5번의 결말", "ok"), ("17:50", "한국인, 원래는 해외여행 금지였다? 50살 넘어야 갔던 시절", "ok")),
    ("1/14", "목", ("17:50", "나이키 -81%, 지금 사면? (실적 반영 · 12/19 녹음 · 렌더)", "wip"), ("17:50", "설 기차표는 왜 매번 매진일까? 길바닥 밤샘부터 대기번호 100만 번까지", "ok")),
    ("1/18", "월", ("17:50", "나스닥 꼭대기 날 5천만 원, 빅테크 7개 중 하나만 샀다면?", "ok"), ("17:50", "패딩 속 99%는 털이 아니다? 패딩이 따뜻한 진짜 이유", "ok")),
    ("1/21", "목", ("17:50", "세계 최악의 타이밍, 꼭대기에서만 8번 산 남자의 결말", "wip"), ("17:50", "줄이 끊어진 엘리베이터, 바닥 직전 점프하면 살까?", "wip")),
]
col = {"pub": (120, 120, 120), "ok": (46, 160, 90), "wip": (230, 140, 20), "fix": (200, 60, 60), "draft": (60, 110, 210), "empty": (150, 150, 150), "event": (90, 90, 200)}
lab = {"pub": "공개됨", "ok": "공개 대기", "wip": "녹음 · 렌더 중", "fix": "FOMC 뒤 수정", "draft": "초안 승인 대기", "empty": "", "event": ""}
W = 1800; X0, XD, XS, XK = 40, 250, 1000, 1760; RH = 120
H = 270 + len(rows) * (RH + 16) + 140
im = Image.new("RGB", (W, H), (246, 244, 239)); d = ImageDraw.Draw(im)
d.text((X0, 34), TITLE, font=f("Bold", 58), fill=(25, 28, 40))
d.text((X0, 108), "롱폼만 표시 · 매주 월 · 목 17:50 · 쇼츠는 같은 날 18:20 · 21:20 + 다음 날 12:20 (노란 줄 = 오늘)", font=f("Regular", 30), fill=(110, 110, 110))
y = 170
d.rounded_rectangle((XD - 10, y, XS - 30, y + 64), 14, fill=(20, 40, 90)); d.text((XD + 10, y + 12), "주식 악어새", font=f("Bold", 36), fill="white")
d.rounded_rectangle((XS - 10, y, XK, y + 64), 14, fill=(40, 110, 70)); d.text((XS + 10, y + 12), "악어새 지식창고", font=f("Bold", 36), fill="white")
y += 84
def cell(c, x, y, xmax):
    if not c: return
    t, txt, st = c; cc = col[st]; yy = y + 32
    if st == "event":
        d.rounded_rectangle((x, yy - 6, xmax - 10, yy + 52), 12, fill=(232, 232, 250)); d.text((x + 16, yy + 6), f"{t}  {txt}", font=f("Bold", 28), fill=cc); return
    if st == "empty":
        d.rounded_rectangle((x, yy - 6, xmax - 10, yy + 52), 12, outline=cc, width=3); d.text((x + 16, yy + 8), txt, font=f("Regular", 28), fill=cc); return
    d.rounded_rectangle((x, yy - 6, xmax - 10, yy + 52), 12, fill=(255, 255, 255), outline=cc, width=4)
    d.text((x + 16, yy + 5), t, font=f("Bold", 30), fill=cc)
    tw = d.textlength(lab[st], font=f("Bold", 22)); maxw = xmax - tw - 70 - (x + 120)
    s = txt
    while d.textlength(s, font=f("Bold", 28)) > maxw: s = s[:-2] + "…"
    d.text((x + 120, yy + 7), s, font=f("Bold", 28), fill=(25, 28, 40))
    d.rounded_rectangle((xmax - tw - 46, yy + 8, xmax - 22, yy + 40), 10, fill=cc); d.text((xmax - tw - 34, yy + 10), lab[st], font=f("Bold", 22), fill="white")
for dt, wd, stk, sci in rows:
    d.rounded_rectangle((X0 - 10, y, XK, y + RH), 18, fill=(255, 248, 220) if dt == TODAY else (255, 255, 255))
    d.text((X0 + 10, y + 14), dt, font=f("Bold", 46), fill=(25, 28, 40)); d.text((X0 + 12, y + 70), wd + "요일", font=f("Regular", 28), fill=(110, 110, 110))
    d.line((XS - 20, y + 14, XS - 20, y + RH - 14), fill=(225, 222, 215), width=3)
    cell(stk, XD, y, XS - 30); cell(sci, XS, y, XK)
    y += RH + 16
y += 10
d.text((X0, y), "범례", font=f("Bold", 28), fill=(25, 28, 40)); x = X0 + 90
for st in ("ok", "wip"):
    d.rounded_rectangle((x, y + 2, x + 30, y + 32), 8, fill=col[st]); d.text((x + 40, y), lab[st], font=f("Regular", 28), fill=(60, 60, 60)); x += d.textlength(lab[st], font=f("Regular", 28)) + 100
d.text((X0, y + 50), "20편 업로드·예약 완료 · 나이키 12/19 녹음·렌더 → 확인 후 업로드 · 1/21 두 편 클립 반영·녹음 중", font=f("Regular", 26), fill=(140, 60, 60))
im.save(OUT); print(OUT)
