"""AI 일러스트 만들기 (Gemini 이미지 · 2026-11-14 사용자 벤치마킹: '다채롭지만 한 장면에 한 그림' 펠트 · 점토 미니어처 디오라마)

  python tools/aiimage.py <이름> "<장면 설명(영어 권장)>" [--aspect 16:9]
     → assets/photos/<이름>.png + <이름>.json (출처: AI 생성 이미지)
  같은 이름이 있으면 다시 만들지 않음 (--force 로 다시)

키: 환경 Network secrets — generativelanguage.googleapis.com / x-goog-api-key (Gemini TTS와 같은 키)
스타일은 STYLE로 고정해 영상 전체가 한 톤으로 보이게. 글자는 넣지 않는다(모델이 엉터리 글자를 그림).
"""
import base64
import json
import sys
import time
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "photos"
MODEL = "gemini-2.5-flash-image"
STYLE = ("A cozy handmade felt-and-clay miniature diorama, tiny clay figures, soft warm studio lighting, shallow depth of field, "
         "tilt-shift look, rich but harmonious colors, cinematic composition. "
         "Absolutely no text, no letters, no numbers, no writing, no logos, no signs anywhere in the image. Scene: ")


STYLES = {"felt": STYLE,
          # 12/3 사용자: '숨겨진 공학사전' 같은 3D 미니어처 디오라마(무광 클레이 · 틸트시프트 · 단면도) — 주식 ETF편부터
          "cgi": ("A highly detailed 3D CGI miniature diorama render, isometric three-quarter view, matte clay-like materials, "
                  "soft diffused studio lighting, gentle tilt-shift depth of field, clean cutaway cross-section where useful, "
                  "muted warm grey concrete and beige tones with bright yellow and teal accent colors, tiny realistic people for scale, "
                  "professional engineering-documentary look, high detail. "
                  "Absolutely no text, no letters, no numbers, no writing, no logos, no signs, no labels anywhere in the image. Scene: ")}
CGI_MODEL = "gemini-3-pro-image"
# 12/3 사용자: 디오라마가 다 같은 톤인가? → 다른 느낌 5종 (모두 CGI_MODEL)
STYLES.update({
    "noir": ("A cinematic 3D miniature diorama at night, dark moody background, dramatic low-key lighting with warm practical lights and cool blue rim light, "
             "volumetric haze, glossy wet reflections, tilt-shift depth of field, film still, high contrast, tiny realistic people." + " Absolutely no text, no letters, no numbers, no writing, no logos, no signs, no labels anywhere in the image. Scene: "),
    "paper": ("A handcrafted layered paper-cut diorama, made of stacked colored cardstock layers with visible paper edges and soft drop shadows between layers, "
              "pastel cream, coral and mint palette, soft top light, shallow depth of field, cute but tidy craft look." + " Absolutely no text, no letters, no numbers, no writing, no logos, no signs, no labels anywhere in the image. Scene: "),
    "toy": ("A bright glossy plastic toy-like 3D miniature diorama, rounded chunky shapes like premium designer toys, saturated primary colors (red, yellow, blue) on a clean white studio sweep, "
            "soft global illumination, playful isometric view, tiny round-headed toy figures, no brand." + " Absolutely no text, no letters, no numbers, no writing, no logos, no signs, no labels anywhere in the image. Scene: "),
    "glass": ("A premium futuristic 3D diorama made of frosted glass, brushed aluminium and soft glowing light strips, dark navy gradient background, "
              "cyan and gold accent glow, clean tech keynote aesthetic, subtle reflections, isometric three-quarter view, tiny minimalist figures." + " Absolutely no text, no letters, no numbers, no writing, no logos, no signs, no labels anywhere in the image. Scene: "),
    "gouache": ("A hand-painted gouache illustration of a miniature diorama, visible brush texture, warm storybook colors, soft paper grain, "
                "slightly naive charming shapes, cozy afternoon light, isometric view, tiny painted people." + " Absolutely no text, no letters, no numbers, no writing, no logos, no signs, no labels anywhere in the image. Scene: "),
})



def generate(name, scene, aspect="16:9", force=False, style="felt"):
    out = OUT / f"{name}.png"
    if out.exists() and not force:
        return out
    model = MODEL if style == "felt" else CGI_MODEL
    body = {"contents": [{"parts": [{"text": STYLES[style] + scene}]}],
            "generationConfig": {"responseModalities": ["IMAGE"], "imageConfig": {"aspectRatio": aspect}}}
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
    for k in range(5):
        try:
            req = urllib.request.Request(url, data=json.dumps(body).encode(), headers={"Content-Type": "application/json"})
            res = json.loads(urllib.request.urlopen(req, timeout=180).read())
            for p in res["candidates"][0]["content"]["parts"]:
                if "inlineData" in p:
                    out.write_bytes(base64.b64decode(p["inlineData"]["data"]))
                    meta = {"title": scene[:120], "license": "AI 생성 이미지 (Gemini)", "artist": "AI 생성",
                            "credit": "그림: AI 생성 (Gemini)", "file": out.name}
                    out.with_suffix(".json").write_text(json.dumps(meta, ensure_ascii=False, indent=2))
                    print(out)
                    return out
            raise RuntimeError("이미지 없음")
        except Exception as e:
            print("  재시도", k + 1, str(e)[:100])
            time.sleep(10 + 10 * k)
    raise SystemExit(f"실패: {name}")


if __name__ == "__main__":
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    asp = sys.argv[sys.argv.index("--aspect") + 1] if "--aspect" in sys.argv else "16:9"
    if asp in a:
        a.remove(asp)
    sty = sys.argv[sys.argv.index("--style") + 1] if "--style" in sys.argv else "felt"
    if sty in a:
        a.remove(sty)
    generate(a[0], a[1], asp, "--force" in sys.argv, sty)
