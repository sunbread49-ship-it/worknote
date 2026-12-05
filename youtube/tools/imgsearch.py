"""빙 이미지 검색 → 큰 이미지 받기 (12/5 사용자: 대중적인 이미지 · 로고 · 캐릭터 적극 사용 · 네트워크 열림)
  python3 tools/imgsearch.py "소닉 공식 일러스트 png" sonic 6     → out/_img/sonic/01.jpg … + contact.jpg (후보 보기)
  원본 사이트는 막혀 있으므로 빙 썸네일 서버(th.bing.com)에서 큰 크기로 받는다.
"""
import html
import json
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36"}


def search(q, n=8, extra=""):
    u = "https://www.bing.com/images/search?" + urllib.parse.urlencode({"q": q, "form": "HDRSC2", "first": 1}) + extra
    t = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read().decode("utf-8", "ignore")
    out = []
    for m in re.finditer(r'class="iusc"[^>]*\sm="([^"]+)"', t):
        try:
            d = json.loads(html.unescape(m.group(1)))
        except Exception:
            continue
        tid = re.search(r"id=([^&]+)", d.get("turl", ""))
        if tid:
            out.append({"id": tid.group(1), "murl": d.get("murl", ""), "page": d.get("purl", ""), "title": d.get("t", "")})
        if len(out) >= n:
            break
    return out


def fetch(item, path, w=1600, h=1600):
    u = f"https://th.bing.com/th/id/{item['id']}?w={w}&h={h}&rs=1&pid=ImgDetMain"
    path.write_bytes(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=30).read())
    return path


if __name__ == "__main__":
    from PIL import Image, ImageDraw
    q, name = sys.argv[1], sys.argv[2]
    n = int(sys.argv[3]) if len(sys.argv) > 3 else 8
    od = ROOT / "out/_img" / name
    od.mkdir(parents=True, exist_ok=True)
    items = search(q, n, sys.argv[4] if len(sys.argv) > 4 else "")
    tiles = []
    for i, it in enumerate(items, 1):
        p = od / f"{i:02d}.jpg"
        try:
            fetch(it, p)
            im = Image.open(p); it["size"] = im.size; tiles.append((i, im))
        except Exception as e:
            it["err"] = str(e)[:60]
    (od / "items.json").write_text(json.dumps(items, ensure_ascii=False, indent=1))
    cols = 4; tw = 400
    sheet = Image.new("RGB", (cols * tw, ((len(tiles) + cols - 1) // cols) * (tw + 24)), (230, 230, 230))
    d = ImageDraw.Draw(sheet)
    for k, (i, im) in enumerate(tiles):
        t = im.convert("RGB"); t.thumbnail((tw - 8, tw - 8))
        x, y = (k % cols) * tw, (k // cols) * (tw + 24)
        sheet.paste(t, (x + 4, y + 4)); d.text((x + 6, y + tw + 4), f"{i:02d} {im.size}", fill=(0, 0, 0))
    sheet.save(od / "contact.jpg", quality=85)
    print(od / "contact.jpg", len(tiles))
