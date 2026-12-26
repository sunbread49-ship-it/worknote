"""블라인드 캡처 → 데이터로 확인 쇼츠 (형식 실험 1편 · 12/12 · 업로드 전 사용자 검토)
주제: 블라인드 글 '부동산 폭락이 와도 2019년 전 가격으로 못 가.. 통화량 1.5배 늘었다' → 실제 숫자로 확인 → 판정
형식: 참고 쇼츠(블라인드 캡처 가공형) 문법 + 우리 쇼츠 모양(shorts30 kit30 · Puck 1.12배 · 위 띠 · 도장)
  - 위 띠 고정 훅 + 오른쪽 위 '블라인드 개인 의견' 라벨(영상 내내) · 글/댓글 카드 = 원본 캡처 1~2줄 크롭(닉네임 · 회사명 모자이크,
    앱 메뉴 · 광고 · 좋아요 수 줄 잘라냄) + 뒤에 키워드 글자 무늬 · 천천히 확대/스크롤
  - (12/12 사용자 피드백) 톤 = 커뮤니티 잡담 전하기: '그렇다는데~ 실제로는 이렇더라 · 또 다른 의견으로 ㅋㅋ' · 숫자 확인은 가볍게(M2 1.67배 · 일본 2.6배/-21% 도장만) · 차트 없음
  - 엔딩 B(댓글 유도 질문) · 롱폼 없음 → '풀영상은 아래 클릭' 끔 · 인사 · 구독 멘트 없음 · 매수/매도 권유 없음 · 정치 댓글 제외

숫자 (2026-12-12 확인 · 웹 검색 결과의 언론 인용 · 원자료 ECOS/BOJ/KB 사이트는 이 환경에서 접속 차단)
  [한국 M2 · 수익증권 포함 '종전 기준' M2 · 평잔]
    2019년 12월 2,912.4조 원 (전년비 +7.9%) — 한국은행 '2019년 12월 통화 및 유동성' 인용 아시아경제
      https://www.asiae.co.kr/en/article/2020021410530736225
    2026년 9월 4,863.6조 원 (전년비 +9.9%) — 한국은행 '2026년 9월 통화 및 유동성'(2026.11.13) 인용 보도
      https://www.etoday.co.kr/news/view/2647860 · https://newsway.co.kr/news/view?ud=2026111311003622029
    → 1.67배. (2026년 1월부터 공식 M2는 수익증권을 뺀 '개편 M2' = 2026년 9월 4,283.9조 · 전년비 +5.5%.
       개편 M2의 2019년 12월 값은 확인 못 함 → 같은 기준(종전 M2)끼리 비교)
  [서울 아파트 · KB 월간 중위 매매가격]
    2019년 12월 8억 9,751만 원 — https://www.dt.co.kr/article/11290032 (KB국민은행 인용)
    2026년 11월 13억 3,333만 원 — https://www.fnnews.com/news/202611291323183654 (KB 월간 주택가격동향)
    → 1.49배 (중위가격은 거래 단지 구성에 따라 움직이는 값 · 지수 아님)
  [2022년 서울 아파트 실거래가격지수 -22%(역대 최대 하락)] 한국부동산원 · 경향신문 2023.2
      https://www.khan.co.kr/article/202302160721001
    그동안 M2 전년비 증가율은 2021년 12월 13.2%에서 둔화만 했고 첫 전월비 감소는 2023년 1월(9년 5개월 만)
      https://www.etoday.co.kr/news/view/2230589 · https://www.blockmedia.co.kr/archives/466325
  [일본] M2 1991년 12월 505.5조 엔 (FRED MYAGM2JPM189S, 일본은행 M2+CD)
         → 2026년 11월 1,295.3조 엔 (일본은행 マネーストック 速報 인용 https://www.japan-planners.com/blog/8217/) = 2.56배
         (참고: 광의 M3도 1991년 770조 → 2023년 1,597조 엔 = 2.1배 · FRED MABMM301JPM189S)
         주택가격 BIS 명목 지수 1991년 1분기 182.8 → 2025년 4분기 144.6 = -21% (FRED QJPN628BIS)
         → '통화량 4배'는 과장(2.6배) · '부동산 안 올랐다'는 맞음(34년 지나도 1991년보다 21% 낮음)
  판정: '통화량 1.5배' = 맞음(오히려 1.67배) / '그래서 2019년 가격 못 간다' = 반만 맞음(돈이 늘어도 값은 떨어질 수 있음)

  python3 shorts30/blind_m2_house.py 1 [--draft]
"""
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import kit30 as K  # noqa: E402
from kit30 import YEL, RED, GRN, WHITE, INK, W, TOP, BOT  # noqa: E402
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402

OUT = K.ROOT / "out" / "blind_m2_house" / "shorts30"
UP = Path("/root/.claude/uploads/b5a466e2-fc68-5327-9d49-14d67513111a")
CROPS = K.ROOT / "assets" / "blind"          # (git 제외 폴더) 모자이크 끝난 크롭만 저장
K.FULL_CTA[0] = False                        # 롱폼 없음 → '풀영상은 아래 클릭' 없음(kit30 12/12: 켜면 첫 프레임부터 고정 → 반드시 끔)
# 12/12 코디네이터: 3~4초 넘게 화면이 멈춰 있지 않게 — 긴 장면엔 중간에 태그 · 도장이 새로 뜸

# 크롭: (원본, (x0, y0, x1, y1), [모자이크 칸 (x0, y0, x1, y1)]) — 원본 좌표 · 닉네임 · 회사명 줄은 통째로 모자이크
#   앱 메뉴 · 광고 · '좋아요 N · 대댓글' 줄은 크롭 밖 · 정치/비방 댓글은 쓰지 않음
CARD_SRC = {
    "post":     ("03f49cb7-image.jpg", (40, 185, 1000, 728), [(150, 180, 640, 300)]),
    "c_rate":   ("2a69178d-image.jpg", (40, 262, 920, 393), [(40, 262, 330, 316)]),
    "c_imf":    ("2a69178d-image.jpg", (100, 1045, 910, 1175), [(100, 1045, 370, 1100)]),
    "c_drop":   ("2a69178d-image.jpg", (100, 1345, 560, 1478), [(100, 1345, 560, 1402)]),
    "c_jjajang": ("5a0504c3-image.jpg", (40, 512, 720, 640), [(40, 512, 500, 566)]),
    "c_2324":   ("5a0504c3-image.jpg", (40, 1117, 970, 1305), [(40, 1117, 420, 1172)]),
    "c_japan":  ("ad587e5f-image.jpg", (40, 1602, 840, 1795), [(40, 1602, 360, 1660)]),
}


def mosaic(im, box, block=22):
    reg = im.crop(box)
    w, h = reg.size
    small = reg.resize((max(1, w // block), max(1, h // block)), Image.BILINEAR)
    reg = small.resize((w, h), Image.NEAREST).filter(ImageFilter.GaussianBlur(3))
    im.paste(reg, box[:2])


def crop_card(name):
    CROPS.mkdir(parents=True, exist_ok=True)
    p = CROPS / f"{name}.png"
    if p.exists():
        return Image.open(p).convert("RGBA")
    src, box, mos = CARD_SRC[name]
    im = Image.open(UP / src).convert("RGB")
    for b in mos:
        mosaic(im, b)
    im = im.crop(box)
    im.save(p)
    return im.convert("RGBA")


_card = {}


def card(name, maxw=1050, maxs=2.0):
    """흰 둥근 카드 + 크롭(가로 꽉 · 짧은 댓글은 최대 2배 확대)"""
    if name not in _card:
        c = crop_card(name)
        s = min(maxs, (maxw - 40) / c.width)
        c = c.resize((int(c.width * s), int(c.height * s)), Image.LANCZOS)
        b = Image.new("RGBA", (c.width + 40, c.height + 36), (0, 0, 0, 0))
        ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 28, fill=(255, 255, 255, 255))
        b.alpha_composite(c, (20, 18))
        _card[name] = b
    return _card[name]


_pat = {}


def pattern(word):
    """뒤 키워드 글자 무늬 (참고 영상: '광팔이' · 'ㅋㅋㅋ' 반복) — 비스듬히 흐르게"""
    if word not in _pat:
        t = K.T(word, 120, (255, 255, 255))
        lay = Image.new("RGBA", (W * 2, BOT - TOP + 400), (0, 0, 0, 0))
        y, row = 0, 0
        while y < lay.height:
            x = -(row % 2) * t.width // 2
            while x < lay.width:
                lay.alpha_composite(t, (int(x), y))
                x += t.width + 70
            y += t.height + 40
            row += 1
        a = lay.getchannel("A").point(lambda v: v * 0.10)
        lay.putalpha(a)
        _pat[word] = lay
    return _pat[word]


def v_blind(f, lt, d, v):
    """블라인드 카드 1~2장 (위에서 툭 내려와 천천히 확대) + 뒤 키워드 무늬 + (선택) 도장"""
    K.bg_dark(f, (28, 30, 44), (8, 8, 14))
    pt = pattern(v.get("bg", "통화량"))
    sh = int(60 * lt)
    f.alpha_composite(pt.crop((sh, 0, sh + W, BOT - TOP + 40)), (0, TOP - 20))
    cards = v["cards"]
    ims = [card(c, maxs=v.get("maxs", 2.0)) for c in cards]
    gap = 40
    tot = sum(im.height for im in ims) + gap * (len(ims) - 1)
    cy = (TOP + BOT) / 2 + v.get("dy", 0)
    y = cy - tot / 2 - 18 * K.ease(lt / max(d, 0.1))      # 천천히 위로 흐름(스크롤)
    for i, (nm, im) in enumerate(zip(cards, ims)):
        t0 = v.get("ats", [0.0, 0.45, 0.9])[i]
        if lt >= t0:
            k = K.ease((lt - t0) / 0.22)
            z = 1.0 + 0.04 * K.ease(lt / max(d, 0.1))           # 천천히 확대
            K.paste(f, im, (W / 2, y + im.height / 2 - (1 - k) * 60), "mm", k, z)
        y += im.height + gap
    if v.get("tag"):
        s, op = K.slam(lt, v.get("tag_at", 0.3))
        if op:
            K.pill(f, v["tag"], (W / 2, TOP + 70), v.get("tag_color", YEL), size=56, op=op)
    if v.get("stamp"):
        s, op = K.slam(lt, v.get("stamp_at", 0.5), 0.2)
        if op:
            col = tuple(v.get("stamp_color", YEL))
            im = K.T(v["stamp"], v.get("stamp_size", 110), INK if col == YEL else WHITE)
            b = Image.new("RGBA", (im.width + 60, im.height + 30), (0, 0, 0, 0))
            ImageDraw.Draw(b).rounded_rectangle((0, 0, b.width - 1, b.height - 1), 26, fill=col + (255,))
            b.alpha_composite(im, (30, 15))
            b = b.rotate(v.get("stamp_rot", -6), expand=True, resample=Image.BICUBIC)
            dx, dy = K.shake(lt, v.get("stamp_at", 0.5) + 0.2, 10)
            K.paste(f, b, (v.get("stamp_x", W / 2) + dx, v.get("stamp_y", BOT - 90) + dy), "mm", op, s)


K.VIS["blind"] = v_blind

_banner0 = K.banner


def banner_label(l1, l2, theme):
    """위 띠 + 오른쪽 아래 '블라인드 개인 의견' 라벨 (영상 내내 고정)"""
    b = _banner0(l1, l2, theme).copy()
    t = K.T("블라인드 개인 의견", 38, (235, 235, 240))
    p = Image.new("RGBA", (t.width + 30, t.height + 14), (0, 0, 0, 0))
    ImageDraw.Draw(p).rounded_rectangle((0, 0, p.width - 1, p.height - 1), 12, fill=(70, 72, 86, 255))
    p.alpha_composite(t, (15, 7))
    b.alpha_composite(p, (W - p.width - 24, TOP - p.height - 14))
    return b


K.banner = banner_label

GRAY = (150, 150, 165)

S1 = [   # 12/12 사용자: '커뮤니티 잡담' 톤 · 숫자 확인은 가볍게 1~2번 · 무거운 차트 없음
    {"say": "부동산 폭락 와도 2019년 가격으론 못 간다?",
     "subs": ["부동산 폭락 와도", "2019년 가격으론", "못 간다?"],
     "vis": {"kind": "blind", "cards": ["post"], "bg": "2019년", "maxs": 1.0}},
    {"say": "근거는 통화량 1.5배라는데, 실제로 보니 1.67배 늘긴 했더라.",
     "subs": ["근거는 통화량", "1.5배라는데,", "실제로 보니", "1.67배 늘긴 했더라."],
     "vis": {"kind": "num", "label": "통화량 M2 · 2019년 말 → 2026년 9월", "big": "1.67배", "color": GRN,
             "sub": "한국은행 · 글쓴이 말 맞음", "sub_hl": "맞음", "sub_hlc": GRN, "sub_at": 2.2, "at": 0.35},
     "sfx": [(0.35, "stamp", 0.6)]},
    {"say": "근데 댓글창이 더 웃김.",
     "vis": {"kind": "blind", "cards": ["c_rate"], "bg": "ㅋㅋㅋ", "tag": "댓글 반응", "tag_at": 0.2}},
    {"say": "짜장면 가격도 2019년 전 가격으로 못 감.",
     "subs": ["짜장면 가격도", "2019년 전 가격으로", "못 감 ㅋㅋ"],
     "vis": {"kind": "blind", "cards": ["c_jjajang"], "bg": "짜장면", "tag": "ㅋㅋㅋ", "tag_at": 1.6}},
    {"say": "돈이 안 줄어도 가격은 떨어진다는 사람도 있고.",
     "subs": ["돈이 안 줄어도", "가격은 떨어진다는", "사람도 있고."],
     "vis": {"kind": "blind", "cards": ["c_drop"], "bg": "떨어짐"}},
    {"say": "또 다른 의견으론, 일본은 통화량 4배 늘 동안 집값 안 올랐다고.",
     "subs": ["또 다른 의견으론,", "일본은 통화량 4배", "늘 동안", "집값 안 올랐다고."],
     "vis": {"kind": "blind", "cards": ["c_japan"], "bg": "일본", "tag": "또 다른 의견", "tag_at": 1.8}},
    {"say": "4배는 좀 과장인데, 버블 꼭대기보다 아직 아래인 건 맞더라.",
     "subs": ["4배는 좀 과장인데,", "버블 꼭대기보다", "아직 아래인 건", "맞더라."],
     "vis": {"kind": "blind", "cards": ["c_japan"], "bg": "일본",
             "stamp": "실제론 2.6배 · 집값은 -21%", "stamp_color": YEL, "stamp_at": 0.3, "stamp_size": 70, "stamp_y": 1050},
     "sfx": [(0.3, "stamp", 0.6)]},
    {"say": "19년은 몰라도, 23년 24년 가격은 갈 수도 있다는 댓글도.",
     "subs": ["19년은 몰라도,", "23년 24년 가격은", "갈 수도 있다는", "댓글도."],
     "vis": {"kind": "blind", "cards": ["c_2324"], "bg": "23~24년", "tag": "중간 의견", "tag_at": 1.8}},
    {"say": "여러분은 2019년 가격, 온다 안 온다?",
     "subs": ["여러분은 2019년 가격,", "온다 vs 안 온다?"],
     "vis": {"kind": "blind", "cards": ["post"], "bg": "2019년", "maxs": 1.0, "dy": -50,
             "stamp": "온다 vs 안 온다?", "stamp_color": YEL, "stamp_at": 0.35, "stamp_size": 84, "stamp_y": 1105}},
]

SETS = {1: (S1, ("", "폭락 와도 2019년 집값 못 간다?"))}

if __name__ == "__main__":
    n = int(sys.argv[1])
    beats, ban = SETS[n]
    K.run(beats, ban, OUT / f"s{n}", theme="stock",
          hl=("1.67배", "1.5배", "4배", "ㅋㅋ", "온다 vs 안 온다?"), argv=sys.argv[2:])
