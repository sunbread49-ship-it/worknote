"""EP036 금리 인상 썸네일 후보 — 검증된 나스닥 -20% 공식(A · S2 · S4) · 배지 박스 없이 노란 키워드"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
import thumb_retitle as RT  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out/ep036_rate_hike/thumbs"
OUT.mkdir(parents=True, exist_ok=True)
ims = {
    "1": RT.make_s2(dict(photo="fed_eccles", bubble="금리 올린 날 샀다면?", l1="금리 인상 그날 매수", l2="7번 중 6번 웃었다", hl="6번", badge=None)),
    "2": RT.make_a(dict(photo="fed_eccles", bubble="다음 주 금리 인상", l1="그날 주식 샀다면", l2="2년 뒤 +25%", hl="+25%", badge=None)),
    "3": RT.make_s4(dict(photo="fed_eccles", bubble="과거 7번 실제 계산", l1="금리 올린 날 1,000만 원", l2="2년 뒤 1,255만", hl="1,255만", badge=None)),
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
