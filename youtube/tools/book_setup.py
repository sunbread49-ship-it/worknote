"""3채널 '책 속의 밤' 초기 설정 (멱등 · 여러 번 돌려도 같은 결과).
  python3 tools/book_setup.py --dry-run      # 무엇을 할지 미리 보기 (토큰 없어도 됨)
  python3 tools/book_setup.py                # 재생목록 3개(없는 것만) 만들기 → book_playlists.json · 채널 설명 · 키워드 적용
  python3 tools/book_setup.py --playlists    # 재생목록만
  python3 tools/book_setup.py --branding     # 채널 설명 · 키워드만
환경 변수: YT_CLIENT_ID · YT_CLIENT_SECRET · YT_REFRESH_TOKEN_BOOK (책 속의 밤 채널로 로그인해 받은 토큰)
안전장치: 토큰의 채널 이름에 '책 속의 밤'이 없으면 아무것도 바꾸지 않고 멈춤(다른 채널에 잘못 적용 방지).
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import upload as U  # noqa: E402

PL_FILE = ROOT / "book_playlists.json"
PLAYLISTS = [   # (제목, 설명 한 줄) · 12/28 사용자
    ("고전 문학", "이름은 다 알지만 끝까지 읽어 본 적 없는 고전, 8분 안팎으로 줄거리와 결말까지 들려 드립니다."),
    ("역사 속 한 장면", "역사가 바뀐 그날 그 자리, 한 장면에서 시작하는 이야기를 잠들기 전에 들려 드립니다."),
    ("전쟁 이야기", "전쟁이 바꾼 사람들의 이야기, 불 끄고 조용히 한 편씩 들려 드립니다."),
]
KEYWORDS = ["오디오북", "수면", "잠잘 때 듣는", "고전", "책 요약", "줄거리", "어린왕자", "역사", "전쟁"]
DESC_FILE = ROOT / "channel3/art/채널설명_초안.txt"
MANUAL = ("→ 스튜디오에서 직접: 맞춤설정 → 기본 정보 → 설명란에 youtube/channel3/art/채널설명_초안.txt 붙여넣기 · "
          "설정 → 채널 → 기본 정보 → 키워드: " + ", ".join(KEYWORDS))


def channel_desc():
    lines = DESC_FILE.read_text(encoding="utf-8").strip().splitlines()
    if lines and lines[0].startswith("["):   # 첫 줄 '[채널 설명 · 책 속의 밤]'은 제목표시
        lines = lines[1:]
    return "\n".join(lines).strip()


def kw_string():
    return " ".join(f'"{k}"' if " " in k else k for k in KEYWORDS)


def load_pl():
    return json.loads(PL_FILE.read_text(encoding="utf-8")) if PL_FILE.exists() else {}


def save_pl(m):
    PL_FILE.write_text(json.dumps(m, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def me(tok):
    it = U.call("GET", f"{U.API}/youtube/v3/channels?part=snippet,brandingSettings&mine=true", tok).get("items", [])
    if not it:
        raise SystemExit("토큰에 연결된 채널이 없습니다")
    c = it[0]
    title = c["snippet"]["title"]
    if "책 속의 밤" not in title.replace("책속의밤", "책 속의 밤"):
        raise SystemExit(f"토큰 채널이 '{title}' 입니다 — '책 속의 밤' 채널 토큰(YT_REFRESH_TOKEN_BOOK)이 아니라서 멈춥니다")
    return c


def playlists(tok, dry):
    m = load_pl()
    have = {}
    if tok:
        have = {p["snippet"]["title"]: p["id"] for p in
                U.call("GET", f"{U.API}/youtube/v3/playlists?part=snippet&mine=true&maxResults=50", tok).get("items", [])}
    for title, desc in PLAYLISTS:
        pid = have.get(title) or m.get(title)
        if pid:
            m[title] = pid
            print(f"재생목록 있음 {title} → {pid}")
            continue
        if dry:
            print(f"재생목록 만들기(미리보기) {title} · {desc}")
            continue
        body = {"snippet": {"title": title, "description": desc, "defaultLanguage": "ko"}, "status": {"privacyStatus": "public"}}
        m[title] = U.call("POST", f"{U.API}/youtube/v3/playlists?part=snippet,status", tok, body)["id"]
        print(f"재생목록 ✔ {title} → {m[title]}")
        save_pl(m)
    if not dry:
        save_pl(m)
    return m


def branding(tok, dry, c=None):
    desc, kw = channel_desc(), kw_string()
    print(f"채널 설명 {len(desc)}자 · 키워드: {kw}")
    if dry:
        print("  (미리보기) channels.update part=brandingSettings · defaultLanguage ko · country KR")
        return
    try:
        c = c or me(tok)
        bs = c.get("brandingSettings", {})
        ch = dict(bs.get("channel", {}))
        ch.update({"description": desc, "keywords": kw, "defaultLanguage": "ko", "country": "KR"})
        img = {k: v for k, v in (bs.get("image") or {}).items() if k == "bannerExternalUrl"}   # 빠뜨리면 배너가 지워질 수 있어 그대로 다시 보냄
        body = {"id": c["id"], "brandingSettings": {"channel": ch, **({"image": img} if img else {})}}
        U.call("PUT", f"{U.API}/youtube/v3/channels?part=brandingSettings", tok, body)
        print("채널 설명 · 키워드 ✔")
    except (RuntimeError, KeyError) as e:   # 실패해도 업로드 준비는 계속 · 사용자가 스튜디오에서 직접
        print("채널 설명 · 키워드 적용 실패(무시):", str(e)[:200])
        print(MANUAL)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--playlists", action="store_true")
    ap.add_argument("--branding", action="store_true")
    a = ap.parse_args()
    both = not (a.playlists or a.branding)
    U.CHANNEL = "BOOK"
    tok = c = None
    if not a.dry_run:
        tok = U.access_token()
        c = me(tok)
        print("채널:", c["snippet"]["title"], c["snippet"].get("customUrl", ""))
    if both or a.playlists:
        playlists(tok, a.dry_run)
    if both or a.branding:
        branding(tok, a.dry_run, c)


if __name__ == "__main__":
    main()
