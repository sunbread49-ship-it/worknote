"""나이키 편(ep052 · 1/14 공개 예정 · 아직 렌더 전) 썸네일 6안 v3 (12/17 재작업 · A/B 결과 반영)
  ※ 12/17 장 마감 뒤 2분기 실적 → '지금' 숫자(−81% · 972만 · +414%)가 바뀔 수 있어 6안 모두 그 숫자를 넣지 않음
  A 숫자 대비(F6 · 과거 한 장면)  '1997~2000 · 같은 3년 나이키 vs 나스닥' / '−65% vs +235%'     스우시 건물(어둡게)
  B 시의성 질문                    '반토막만 4번째 나이키' / '지금 사면?'                         나이키 매장 외관(스우시)
  C 진짜 한마디(F7)                '나이키 CEO 엘리엇 힐 · 2026.3' / '"생각보다 오래 걸린다"'      힐 + 스우시
  D 한 줄 박스                     '1984년 반토막, 나이키를 살린 건?'                               1985 에어 조던 1
  E 단정(F2)                       '2024년 6월 28일 나이키' / '상장 이후 최악의 하루'               나이키 러닝화
  F 말풍선 + 답글                  '나이키 물타기만 4번째…' / '계속 사도 돼?' ↳ '나눠 산 결과도 계산해 봄'  신발 상자 벽
  숫자 근거: episode.yaml(1998: 꼭대기 1997/2/13 → 바닥 2000/2/25 −64.9% · 같은 기간 나스닥 +234.9% · 2024-06-28 −20.0% 상장 뒤 최대 하락
             · 2026.3.31 힐 'taking longer than I'd like' · 반토막 2022/9/30 = 4번째 · 물타기 −50/−60/−70/−80% 4번)
  python3 tools/thumb_v2_ep052_nike_minus80.py
"""
from thumb_v2_kit_stock5 import *  # noqa: F401,F403

EP = "ep052_nike_minus80"
KEY = "0114_주식_나이키"


def A():
    im = cover(load("nk_swooshbldg.jpg"), (W, H), (0.5, 0.57))
    im = Image.blend(im, Image.new("RGB", (W, H), (6, 6, 8)), 0.3)
    im = vign(im, 0.5)
    im = bottom_dark(im, 0.35, 200, 1.0)
    tag(im, (64, 330), "1997~2000 · 같은 3년 나이키 vs 나스닥", 48, BLK, YEL)
    # 한 줄: −65%  vs  +235%
    size = 190
    x, y = 50, 420
    b1 = big(im, (x, y), "-65%", size, (255, 70, 60), stroke=12)
    f = T.font(FB, 70)
    vx = b1[2] + 26
    ImageDraw.Draw(im).text((vx, y + size * 0.55), "vs", font=f, fill=YEL, anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
    big(im, (int(vx + f.getlength("vs") + 26), y), "+235%", size, GRN, stroke=12, maxw=W - int(vx + f.getlength("vs") + 26) - 30)
    credit(im, "나이키 꼭대기 1997.2 → 바닥 2000.2 · 나스닥 같은 기간 · 사진: 나이키 매장 건물 간판 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def B():
    im = photo_full("nk_storefront.jpg", (0.5, 0.35), v=0.35)
    im = T.grad(im, "left", 0.88, 0.6)
    tag(im, (64, 380), "반토막만 4번째 나이키", 56, BLK, YEL)
    big(im, (52, 470), "지금 사면?", 170, WHT, stroke=14, maxw=640)
    credit(im, "사진: 나이키 매장 외관 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def C():
    im = photo_full("nk_hill.jpg", (0.5, 0.2), v=0.3)
    im = bottom_dark(im, 0.45, 245, 1.1)
    tag(im, (70, 440), "나이키 CEO 엘리엇 힐 · 2026.3", 46, BLK, YEL)
    big(im, (W // 2, 590), "“생각보다 오래 걸린다”", 118, WHT, stroke=12, maxw=W - 100, anchor="mm")
    credit(im, "발언: 2026.3.31 실적 발표 'taking longer than I'd like' · 사진: 나이키 제공(보도)")
    T.logo(im, "stock")
    return im


def D():
    im = photo_full("nk_aj1.jpg", (0.5, 0.45), v=0.4)
    im = bottom_dark(im, 0.55, 160)
    im = onebox(im, "1984년 반토막, ", "나이키를 살린 건?", size=100)
    credit(im, "사진: 1985 오리지널 에어 조던 1 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def E():
    im = Image.new("RGB", (W, H), (226, 230, 236))
    sh = cover(load("nk_vomero.jpg"), (900, 560), (0.5, 0.4))
    im.paste(sh, ((W - 900) // 2, 0))
    im = vign(im, 0.25)
    im = bottom_dark(im, 0.45, 250, 1.0)
    tag(im, (70, 430), "2024년 6월 28일 나이키 · 하루 −20%", 50, BLK, YEL)
    big(im, (60, 520), "상장 이후 최악의 하루", 140, WHT, stroke=13, maxw=W - 120)
    credit(im, "1980년 상장 뒤 하루 최대 하락 · 사진: 나이키 러닝화 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


def F():
    im = photo_full("nk_boxwall.jpg", (0.5, 0.5), v=0.45, dark=0.2)
    b1 = speech([("나이키 물타기만 4번째…", FB, 50, (60, 60, 66)),
                 ("계속 사도 돼?", FH, 130, RED)], tail_x=0.3)
    im = paste_shadow(im, b1, (60, 50))
    b2 = reply("↳ 나눠 산 결과도 계산해 봄")
    im = paste_shadow(im, b2, (W - b2.width - 60, H - b2.height - 60))
    credit(im, "사진: 나이키 매장 신발 상자 · 네이버 블로그 경유")
    T.logo(im, "stock")
    return im


SET = dict(A=A, B=B, C=C, D=D, E=E, F=F)
NOTE = {"A": "A · 숫자 대비(−65% vs +235%)", "B": "B · 시의성 질문(지금 사면?)", "C": "C · 진짜 한마디(CEO 힐)",
        "D": "D · 한 줄 박스(살린 건?)", "E": "E · 단정(상장 이후 최악의 하루)", "F": "F · 말풍선(계속 사도 돼?)"}
PICK = ["A", "B", "C"]

if __name__ == "__main__":
    build(EP, KEY, SET, NOTE, PICK)
