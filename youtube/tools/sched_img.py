"""업로드 일정표 이미지 (롱폼만 · 12/9 사용자 규칙) → morning_1206/업로드일정_<시작>_<끝>.png
rows 를 고쳐 다시 실행"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
F = str(ROOT / "assets/fonts/Pretendard-%s.otf")
def f(w, s): return ImageFont.truetype(F % w, s)
TODAY = "12/12"
TITLE, OUT = "업로드 일정 · 12/12 ~ 12/31", "/home/user/worknote/morning_1206/업로드일정_1212_1231.png"
# (날짜, 요일, 주식 칸, 지식 칸) · 칸 = (시각, 제목, 상태) 또는 None
rows = [
    ("12/12", "토", None, ("17:50", "별똥별 1g이 TNT 150g? 12월 14일 쌍둥이자리 유성우", "pub")),
    ("12/14", "월", ("17:50", "200일선 깨진 지금, 팔까? 100년 백테스트의 반전", "ok"), ("17:50", "6년 일하라던 위성이 27년 일하고 은퇴했다", "ok")),
    ("12/15", "화", ("17:50", "[특별편] 연금저축 12월 31일에 몰아 넣은 사람, 20년 뒤", "ok"), None),
    ("12/17", "목", ("17:50", "1929년 이후 최악 폭락 온다는 그 사람, 지금은 오른다?", "ok"), ("17:50", "낮이 제일 짧은 동지보다 1월이 더 추운 이유", "ok")),
    ("12/21", "월", ("17:50", "코스피 +2% 반등한 날 5천만 원 넣은 사람들, 1년 뒤", "ok"), ("17:50", "제야의 종은 왜 33번 칠까? 원래는 새벽 4시 종이었다", "ok")),
    ("12/24", "목", ("17:50", "배당락 전날 사서 배당 받고 다음 날 팔면, 남을까?", "ok"), ("17:50", "산타가 하룻밤에 전 세계를 돌려면? 진짜로 계산해 봤더니", "ok")),
    ("12/28", "월", ("17:50", "올해 1등 업종 산 사람 vs 꼴찌 산 사람, 16년 뒤", "ok"), ("17:50", "정전기 '딱' 3만 5천 볼트, 그런데 왜 안 죽을까?", "ok")),
    ("12/31", "목", ("", "롱폼 미정 (1월 효과 · 새해 첫 거래일 후보)", "empty"), ("17:50", "레고, 망한 목수의 나무 장난감 가게가 세계 1위가 되기까지", "ok")),
]
col = {"pub": (120, 120, 120), "ok": (46, 160, 90), "wip": (230, 140, 20), "fix": (200, 60, 60), "draft": (60, 110, 210), "empty": (150, 150, 150), "event": (90, 90, 200)}
lab = {"pub": "공개됨", "ok": "공개 대기", "wip": "렌더 중", "fix": "FOMC 뒤 수정", "draft": "초안 승인 대기", "empty": "", "event": ""}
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
for st in ("pub", "ok"):
    d.rounded_rectangle((x, y + 2, x + 30, y + 32), 8, fill=col[st]); d.text((x + 40, y), lab[st], font=f("Regular", 28), fill=(60, 60, 60)); x += d.textlength(lab[st], font=f("Regular", 28)) + 100
d.text((X0, y + 50), "빈칸: 12/31(목) 주식 롱폼 · 블라인드 쇼츠(주식): 상급지 12/12 12:35 공개됨 · 통화량 12/13(일) 18:20", font=f("Regular", 26), fill=(140, 60, 60))
im.save(OUT); print(OUT)
