"""EP036 금리 인상 썸네일 후보 — 검증된 나스닥 -20% 공식(A · S2 · S4) · 배지 박스 없이 노란 키워드"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_retitle as RT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep036_rate_hike/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
ims = {   # 12/5 사용자: "금리 올린 날 오히려 매수한 사람들의 결말"처럼 궁금하게
    "1": RT.make_s2(dict(photo="fed_eccles", bubble="다들 팔 때 샀다", l1="금리 올린 날", l2="오히려 산 사람들의 결말", hl="결말", badge=None)),
    "2": RT.make_a(dict(photo="fed_eccles", bubble="다음 주 금리 인상", l1="금리 올린 날 산 사람들", l2="2년 뒤 어떻게 됐을까?", hl="어떻게", badge=None)),
    "3": RT.make_s4(dict(photo="fed_eccles", bubble="과거 7번 실제 계산", l1="금리 인상 날 매수", l2="딱 1번 크게 잃었다", hl="1번", badge=None)),
}
for k, im in ims.items():
    im.save(OUT / f"{k}.png")
sh = Image.new("RGB", (3 * 650 + 10, 420), (245, 245, 245))
d = ImageDraw.Draw(sh)
for i, (k, im) in enumerate(ims.items()):
    x = 10 + i * 650
    sh.paste(im.resize((640, 360)), (x, 10)); d.text((x + 4, 376), k, fill=(20, 20, 20))
sh.save(OUT / "비교표.jpg", quality=88)
print(OUT / "비교표.jpg")
