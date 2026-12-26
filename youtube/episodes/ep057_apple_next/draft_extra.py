"""ep057 애플 아이폰 다음은? 초안 PDF(12/20 PD수첩형) 뒤에 붙이는 검수 페이지: 원음 클립 링크표 · 썸네일 8안 비교표
  python3 render.py episodes/ep057_apple_next --draft  →  python3 episodes/ep057_apple_next/draft_extra.py  (out/ep057_apple_next/draft.pdf 에 덧붙임)
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "out/ep057_apple_next"
FB = str(ROOT / "assets/fonts/Pretendard-Bold.otf")
FR = str(ROOT / "assets/fonts/Pretendard-Medium.otf")

CLIPS = [('Q1 · 인트로 0:08 · 과거 · 24.9초 · BGM 없음(박수)', 'https://www.youtube.com/watch?v=MnrJzXM7a6o  원본 2:33.3~2:58.2 (드라이브 업로드본 · 원본 640x352)',
          '"An iPod. A phone. Are you getting it? … These are not three separate devices. This is one device. And we are calling it iPhone."',
          '자막: 아이팟. 전화. 이제 아시겠어요? / 세 개의 기기가 아닙니다. 하나의 기기예요. / 이름은 아이폰입니다.'),
         ('Q2 · 1부 1:47 · 과거 · 17.6초 · BGM 없음', 'https://www.youtube.com/watch?v=UpGIJG02-Mw  원본 2:11.4~2:29.0 (CNBC 2023.5.6 버크셔 주총)',
          '"Maybe they\'ll pay $1,500 or whatever it may be for a phone. And these same people pay $35,000 for having a second car. And if they had to give up a second car or give up their iPhone, they\'d give up their second car. I mean, it\'s an extraordinary product."',
          '자막: 폰 하나에 1,500달러쯤 내고, / 같은 사람들이 두 번째 차에는 3만 5천 달러를 내죠. / 두 번째 차와 아이폰 중 하나를 포기하라면, 두 번째 차를 포기할 겁니다. / 정말 대단한 제품이에요.'),
         ('Q4 · 3부 아이폰 4:23 · 미래 · 15초 · 노래 BGM', 'https://www.youtube.com/watch?v=6DPaNzHxq-w  원본 0:00~0:15 (Apple "The new iPhone Duo")',
          '대사 없음(가사 있는 노래만) · 듀오를 펼치는 장면 · 0:28 뒤 통신사 로고 구간은 안 씀',
          '자막: 없음(원음 노래) · 출처 칩 "애플 공식 영상 \'The new iPhone Duo\'"'),
         ('Q3 · 3부 AI 4:53 · 미래 · 14.3초 · 내레이션 + 배경 음악', 'https://www.youtube.com/watch?v=2PW5y3zAvPE  원본 0:04.6~0:18.9 (Apple "Apple\'s next big step for Siri and iPhone")',
          '"Hello. The Siri AI glow up hits the small screen. See Siri AI in the role of a lifetime, your personal assistant. Ask Siri AI anything and revisit your conversations with ease in a new dedicated app."',
          '자막: 안녕하세요. 시리 AI가 화면 속으로 변신해 왔어요. / 시리 AI의 일생일대 배역, 당신의 개인 비서. / 무엇이든 묻고, 새 전용 앱에서 지난 대화도 쉽게 다시 보세요.')]


def f(p, s):
    return ImageFont.truetype(p, s)


def wrap(d, text, font, w):
    out, line = [], ""
    for ch in text:
        if d.textlength(line + ch, font=font) > w:
            out.append(line)
            line = ch
        else:
            line += ch
    return out + [line]


def page(title):
    im = Image.new("RGB", (1440, 1080), (250, 248, 242))
    d = ImageDraw.Draw(im)
    d.text((40, 30), title, font=f(FB, 40), fill=(31, 51, 80))
    return im, d



def main():
    pages = []
    im, d = page('원음 클립 4개 · 실제 원본 컷 12/21 (합계 71.8초 · 총 7:00)')
    y = 110
    for tag, url, seg, what in CLIPS:
        d.text((40, y), tag, font=f(FB, 28), fill=(210, 56, 46))
        y += 40
        for ln in wrap(d, url, f(FB, 25), 1360):
            d.text((60, y), ln, font=f(FB, 25), fill=(31, 51, 80))
            y += 34
        for ln in wrap(d, seg, f(FR, 25), 1360):
            d.text((60, y), ln, font=f(FR, 25), fill=(95, 101, 112))
            y += 33
        for ln in wrap(d, what, f(FR, 27), 1360):
            d.text((60, y), ln, font=f(FR, 27), fill=(26, 29, 36))
            y += 36
        y += 14
    d.text((40, y + 10), "※ 원본 = 사용자 드라이브 업로드 4개 · faster-whisper STT로 구간 · 자막 확정(번역은 원문 그대로) · 스튜디오 앵커 구간 없음", font=f(FR, 24), fill=(95, 101, 112))
    pages.append(im)
    tt = OUT / "titles.txt"
    if tt.exists():
        im, d = page("제목 10개 (★ = 1번 · 예비 2개)")
        y = 120
        for ln in tt.read_text().splitlines():
            d.text((60, y), ln, font=f(FR, 34), fill=(26, 29, 36))
            y += 62
        pages.append(im)
    th = OUT / "thumbs/비교표.jpg"
    if th.exists():
        im, d = page('썸네일 8안 · pick3 = A 기본(첫 장면 · 밝은 명동 매장 로고) · B 숫자(챗GPT 나온 날 5천만 원 애플 vs MS) · F 한 색(올해 주가 애플만 +24%)')
        s = Image.open(th).convert("RGB")
        s.thumbnail((1380, 940))
        im.paste(s, (30, 110))
        pages.append(im)
    pdf = OUT / "draft.pdf"
    dr = sorted((OUT / "draft").glob("*.jpg"))
    base = [Image.open(p).convert("RGB") for p in dr]
    allp = base + pages
    allp[0].save(pdf, save_all=True, append_images=allp[1:], resolution=96)
    print("draft.pdf ←", len(base), "+", len(pages), "쪽")


if __name__ == "__main__":
    main()
