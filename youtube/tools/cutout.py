"""자유 라이선스 사진에서 인물 · 캐릭터 누끼 따기 (12/5) — ISNet(rembg 공개 모델, ~/.u2net/isnet-general-use.onnx) + onnxruntime
  python3 tools/cutout.py <사진 이름> <결과 이름> x0 y0 x1 y1   → assets/photos/<결과>.png (투명 배경, 여백 잘라냄) + 출처 json 복사
"""
import json
import sys
from pathlib import Path

import numpy as np
import onnxruntime as ort
from PIL import Image, ImageFilter

PH = Path(__file__).resolve().parent.parent / "assets" / "photos"
MODEL = Path.home() / ".u2net" / "isnet-general-use.onnx"


def mask(im):
    s = ort.InferenceSession(str(MODEL), providers=["CPUExecutionProvider"])
    x = np.asarray(im.convert("RGB").resize((1024, 1024), Image.BICUBIC), dtype=np.float32) / 255.0
    x = (x - 0.5) / 1.0
    x = x.transpose(2, 0, 1)[None]
    y = s.run(None, {s.get_inputs()[0].name: x})[0][0, 0]
    y = (y - y.min()) / (y.max() - y.min() + 1e-9)
    return Image.fromarray((y * 255).astype(np.uint8)).resize(im.size, Image.BICUBIC)


def main(src, out, box):
    p = next(q for q in PH.glob(src + ".*") if q.suffix.lower() in (".jpg", ".jpeg", ".png"))
    im = Image.open(p).convert("RGB").crop(box)
    m = mask(im).filter(ImageFilter.GaussianBlur(0.8))
    m = m.point(lambda v: 0 if v < 40 else (255 if v > 200 else int((v - 40) * 255 / 160)))
    rgba = im.convert("RGBA"); rgba.putalpha(m)
    rgba = rgba.crop(m.getbbox())
    rgba.save(PH / f"{out}.png")
    js = p.with_suffix(".json")
    if js.exists():
        (PH / f"{out}.json").write_text(js.read_text())
    print(PH / f"{out}.png", rgba.size)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], tuple(int(v) for v in sys.argv[3:7]))
