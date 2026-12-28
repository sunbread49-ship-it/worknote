"""YouTube 자동 업로드 (YouTube Data API v3, 표준 라이브러리만 사용).

  python tools/upload.py episodes/ep004_templeton_vix --dry-run                 # 무엇을 올릴지 미리 보기
  python tools/upload.py episodes/ep004_templeton_vix --long                    # 롱폼만 (비공개)
  python tools/upload.py episodes/ep004_templeton_vix --shorts 1,2,3            # 쇼츠만
  python tools/upload.py episodes/ep004_templeton_vix --long --shorts 1,2,3 \\
        --publish-at 2026-11-10T18:00 --shorts-every 1d                         # 예약 공개 (롱폼 18시, 쇼츠는 다음 날부터 하루 1개)
  python tools/upload.py --check                                                # 인증·채널 확인
  python tools/upload.py channel3/ep001_little_prince --long --queue --dry-run  # 3채널 '책 속의 밤'(롱폼만 · upload_meta.json 기준)

필요한 환경 변수 (클라우드 환경 설정 → 환경 변수):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN (+ _SCIENCE 지식 · _BOOK 책 속의 밤)

업로드 내용
  롱폼: out/<ep>/video.mp4 + 제목·설명(설명란.txt 기준, 챕터 포함) + 태그 + 대표 썸네일 + 한국어 자막(captions.srt)
  쇼츠: out/<ep>/shorts/shortN.mp4 + episode.yaml shorts[N].yt_title / yt_desc
  결과는 youtube/uploads.json 에 기록(커밋할 것) → 같은 파일을 두 번 올리지 않음
  --publish-at next → 다음 빈 화·금·토 18:00 KST 롱폼, 쇼츠는 다음 날부터 하루 1개

주의
  - API 프로젝트가 YouTube 감사(audit)를 통과하기 전에는 업로드 영상이 '비공개'로 잠긴다.
    그 전에는 예약 공개(publishAt)도 적용되지 않으므로, 스튜디오에서 공개로 바꿔야 한다.
  - 하루 기본 할당량 10,000: 업로드 1건 1,600 · 썸네일 50 · 자막 400 → 하루 롱폼 1 + 쇼츠 3 정도가 안전
"""
import argparse
import datetime as dt
import json
import mimetypes
import os
import sys
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
KST = dt.timezone(dt.timedelta(hours=9))
API = "https://www.googleapis.com"


# ── 인증 ─────────────────────────────────────────────────────────
CHANNEL = os.environ.get("YT_CHANNEL", "")  # "" = 주식 악어새, "SCIENCE" = 악어새 지식창고 (--channel science), "BOOK" = 책 속의 밤 (--channel book)
QUEUE_NAME = {"": "stock", "SCIENCE": "science", "BOOK": "book"}            # publish_queue.json 채널 이름
PLAYLIST_FILE = {"": "stock_playlists.json", "SCIENCE": "science_playlists.json", "BOOK": "book_playlists.json"}


def access_token():
    rt = "YT_REFRESH_TOKEN" + (f"_{CHANNEL}" if CHANNEL else "")
    need = ["YT_CLIENT_ID", "YT_CLIENT_SECRET", rt]
    miss = [k for k in need if not os.environ.get(k)]
    if miss:
        raise SystemExit(f"환경 변수가 없습니다: {', '.join(miss)} (youtube/UPLOAD_SETUP.md 참고)")
    body = urllib.parse.urlencode({
        "client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
        "refresh_token": os.environ[rt], "grant_type": "refresh_token"}).encode()
    try:
        with urllib.request.urlopen("https://oauth2.googleapis.com/token", body, timeout=30) as r:
            return json.loads(r.read())["access_token"]
    except urllib.error.HTTPError as e:
        raise SystemExit(f"토큰 발급 실패 {e.code}: {e.read().decode()[:300]}\n"
                         "→ 리프레시 토큰이 만료됐을 수 있습니다(동의 화면이 '테스트' 상태면 7일 만료). UPLOAD_SETUP.md 4단계 참고")


def call(method, url, token, data=None, headers=None, raw=False):
    h = {"Authorization": f"Bearer {token}"}
    if headers:
        h.update(headers)
    if data is not None and not isinstance(data, (bytes, bytearray)):
        data = json.dumps(data).encode()
        h.setdefault("Content-Type", "application/json; charset=UTF-8")
    req = urllib.request.Request(url, data=data, headers=h, method=method)
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            return r if raw else (json.loads(r.read() or b"{}"))
    except urllib.error.HTTPError as e:
        msg = e.read().decode()[:600]
        if "quotaExceeded" in msg or "uploadLimitExceeded" in msg:
            raise SystemExit("오늘 업로드 한도를 넘었습니다. 내일 다시 실행하세요.\n" + msg)
        raise RuntimeError(f"{method} {url.split('?')[0]} → {e.code}: {msg}")


# ── 업로드 동작 ───────────────────────────────────────────────────
# AI 표시(변경·합성 콘텐츠) · 채널별 (2026-11-22 사용자: AI 음성 사용 표시)
AI_LABEL = {"": True, "SCIENCE": True, "BOOK": True}   # 12/28 3채널: AI 이미지 · AI 음성


def upload_video(token, path, title, desc, tags, publish_at=None, category="27"):
    status = {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": AI_LABEL.get(CHANNEL, False)}
    if publish_at:
        status["publishAt"] = publish_at.astimezone(dt.timezone.utc).isoformat().replace("+00:00", "Z")
    meta = {"snippet": {"title": title[:100], "description": desc[:5000], "tags": tags[:30], "categoryId": category,
                        "defaultLanguage": "ko", "defaultAudioLanguage": "ko"}, "status": status}
    size = Path(path).stat().st_size
    r = call("POST", f"{API}/upload/youtube/v3/videos?uploadType=resumable&part=snippet,status&notifySubscribers=true", token, meta,
             {"X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)}, raw=True)
    loc = r.headers["Location"]
    with open(path, "rb") as fp:
        res = call("PUT", loc, token, fp.read(), {"Content-Type": "video/mp4"})
    return res["id"], res.get("status", {}).get("privacyStatus")


def set_thumbnail(token, vid, img):
    data = Path(img).read_bytes()
    call("POST", f"{API}/upload/youtube/v3/thumbnails/set?videoId={vid}", token, data,
         {"Content-Type": mimetypes.guess_type(str(img))[0] or "image/png"})


def add_captions(token, vid, srt, name="한국어"):
    b = uuid.uuid4().hex
    meta = json.dumps({"snippet": {"videoId": vid, "language": "ko", "name": name, "isDraft": False}}).encode()
    body = (f"--{b}\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n").encode() + meta + \
           (f"\r\n--{b}\r\nContent-Type: application/octet-stream\r\n\r\n").encode() + Path(srt).read_bytes() + \
           f"\r\n--{b}--".encode()
    call("POST", f"{API}/upload/youtube/v3/captions?uploadType=multipart&part=snippet", token, body,
         {"Content-Type": f"multipart/related; boundary={b}"})


def add_to_playlist(token, vid, playlist_id):
    call("POST", f"{API}/youtube/v3/playlistItems?part=snippet", token,
         {"snippet": {"playlistId": playlist_id, "resourceId": {"kind": "youtube#video", "videoId": vid}}})


# ── 에피소드 → 업로드 목록 ─────────────────────────────────────────
def plan_book(ep_dir, want_long, want_shorts, publish_at):
    """3채널(책 속의 밤): channel3/<ep>/upload_meta.json 하나로 롱폼만. 쇼츠 없음. 파일 경로는 meta 기준(절대 또는 ep 폴더 기준)."""
    if want_shorts:
        raise SystemExit("책 속의 밤 채널은 쇼츠가 없습니다(롱폼만)")
    m = json.loads((ep_dir / "upload_meta.json").read_text(encoding="utf-8"))
    P = lambda x: (Path(x) if Path(x).is_absolute() else ep_dir / x) if x else None
    if publish_at is None and m.get("publish_at"):
        publish_at = dt.datetime.fromisoformat(m["publish_at"]).astimezone(KST)
    items = []
    if want_long:
        items.append({"key": "long", "file": P(m["file"]), "title": m["title"], "desc": m["description"].replace("<", "〈").replace(">", "〉"),
                      "tags": m.get("tags", []), "thumb": P(m.get("thumbnail")), "srt": P(m.get("captions")),
                      "publish_at": publish_at, "playlist": m.get("playlist"), "category": str(m.get("category", "27"))})
    return items, ep_dir


def log_key(ep_dir):
    """uploads.json 키: 3채널은 'book_<ep>' (주식 ep001_… 등과 겹치지 않게)"""
    return ("book_" + ep_dir.name) if CHANNEL == "BOOK" else ep_dir.name


def plan(ep_dir, want_long, want_shorts, publish_at, shorts_every):
    if CHANNEL == "BOOK":
        return plan_book(ep_dir, want_long, want_shorts, publish_at)
    import render
    ep, channel = render.load(ep_dir)
    out = ROOT / "out" / ep_dir.name
    yt = ep.get("youtube", {})
    items = []
    if want_long:
        desc_file = out / "설명란.txt"
        if desc_file.exists():  # 첫 줄은 제목, 나머지가 설명(챕터 포함)
            title, _, desc = desc_file.read_text(encoding="utf-8").partition("\n")
            desc = desc.strip()
            desc = desc.replace("<", "〈").replace(">", "〉")   # 12/11: YouTube는 설명란의 < > 를 invalidDescription 으로 거절
        else:
            title, desc = yt.get("title", ep.get("title", "")), yt.get("description", "")
        thumb = out / "thumbnail_pick.jpg"   # 12/6: 2MB 넘는 PNG 대신 JPG 우선
        if not thumb.exists():
            thumb = out / "thumbnail_pick.png"
        if not thumb.exists():
            thumb = out / "thumbnail.png"
        items.append({"key": "long", "file": out / "video.mp4", "title": title.strip(), "desc": desc,
                      "tags": yt.get("tags", []), "thumb": thumb, "srt": out / "captions.srt",
                      "publish_at": publish_at, "playlist": yt.get("playlist")})
    for n in want_shorts:
        sh = ep["shorts"][n - 1]
        when = None
        if publish_at:
            when = publish_at + shorts_every * len([i for i in items if i["key"].startswith("short")]) + \
                (shorts_every if want_long else dt.timedelta(0))
        desc = sh.get("yt_desc", "")
        lid = load_log().get(ep_dir.name, {}).get("long", {}).get("id")
        if lid and "▶ 전체 영상" not in desc:  # 쇼츠 → 롱폼 연결 (설명란 첫 줄)
            desc = f"▶ 전체 영상: https://youtu.be/{lid}\n\n" + desc
        items.append({"key": f"short{n}", "file": out / "shorts" / f"short{n}.mp4", "title": sh.get("yt_title", sh["title"]),
                      "desc": desc, "tags": yt.get("tags", [])[:10], "thumb": None, "srt": None,
                      "publish_at": when, "playlist": None})
    return items, out


SLOT_DAYS = (0, 1, 2, 3, 4, 5, 6)   # 2026-11-16~11-29 매일 롱폼 2주 시험 (이전: 화·금·토 (1, 4, 5))
SLOT_HOUR = 16       # 16:00 KST (2026-11-16 사용자: 노출이 몇 시간~며칠 뒤 붙으니 저녁 피크 전에 미리 · 이전 18:00)
LOG_PATH = ROOT / "uploads.json"  # git에 커밋되는 업로드 기록 (out/ 은 git 제외라 세션이 바뀌면 사라짐)


def load_log():
    return json.loads(LOG_PATH.read_text(encoding="utf-8")) if LOG_PATH.exists() else {}


def next_slot(log, now=None):
    """이미 예약된 롱폼과 겹치지 않는 다음 화·금·토 18:00 (최소 3시간 여유)."""
    now = now or dt.datetime.now(KST)
    taken = {v.get("publish_at", "")[:16] for ep in log.values() for k, v in ep.items() if k == "long" and v.get("publish_at")}
    d = now + dt.timedelta(hours=3)
    cand = d.replace(hour=SLOT_HOUR, minute=0, second=0, microsecond=0)
    if cand < d:
        cand += dt.timedelta(days=1)
    while cand.weekday() not in SLOT_DAYS or cand.isoformat()[:16] in taken:
        cand += dt.timedelta(days=1)
    return cand


BOOK_SLOT = (2, 20)   # 책 속의 밤: 매주 수요일 20:00 KST (12/28 사용자)


def next_book_slot(log, now=None):
    now = now or dt.datetime.now(KST)
    taken = {v.get("publish_at", "")[:16] for k, ep in log.items() if k.startswith("book_") for v in ep.values() if isinstance(v, dict) and v.get("publish_at")}
    cand = (now + dt.timedelta(hours=3)).replace(minute=0, second=0, microsecond=0)
    cand = cand.replace(hour=BOOK_SLOT[1]) if cand.hour <= BOOK_SLOT[1] else (cand + dt.timedelta(days=1)).replace(hour=BOOK_SLOT[1])
    while cand.weekday() != BOOK_SLOT[0] or cand.isoformat()[:16] in taken or cand < now + dt.timedelta(hours=3):
        cand += dt.timedelta(days=1)
    return cand


def book_check(items):
    """3채널 업로드 전 점검(--dry-run에서도): 파일 · 썸네일 2MB · 자막 · 설명 5000자 · 태그 500자 · 재생목록 ID"""
    bad = []
    pm_path = ROOT / PLAYLIST_FILE["BOOK"]
    pm = json.loads(pm_path.read_text()) if pm_path.exists() else {}
    for it in items:
        if not it["file"] or not it["file"].exists():
            bad.append(f"영상 없음 {it['file']}")
        if it["thumb"] and (not it["thumb"].exists() or it["thumb"].stat().st_size > 2_000_000):
            bad.append(f"썸네일 없음 또는 2MB 넘음 {it['thumb']}")
        if it["srt"] and not it["srt"].exists():
            bad.append(f"자막 없음 {it['srt']}")
        if len(it["title"]) > 100 or len(it["desc"]) > 5000:
            bad.append(f"제목 {len(it['title'])}자 / 설명 {len(it['desc'])}자 (한도 100 / 5000)")
        tl = sum(len(t) + (2 if " " in t else 0) for t in it["tags"]) + max(0, len(it["tags"]) - 1)
        if tl > 500:
            bad.append(f"태그 {tl}자 (한도 500)")
        pl = it.get("playlist")
        print(f"    점검: 영상 {it['file'].stat().st_size / 1e6:.0f}MB · 설명 {len(it['desc'])}자 · 태그 {len(it['tags'])}개 {tl}자 · 카테고리 {it.get('category')}"
              f" · 재생목록 {pl or '-'}{' → ' + pm[pl] if pl in pm else (' (ID 없음 — tools/book_setup.py 먼저)' if pl else '')}")
    if bad:
        raise SystemExit("업로드 전 점검 실패: " + " · ".join(bad))


def parse_every(s):
    s = s.strip().lower()
    n, unit = int(s[:-1]), s[-1]
    return dt.timedelta(days=n) if unit == "d" else dt.timedelta(hours=n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("episode", nargs="?")
    ap.add_argument("--long", action="store_true")
    ap.add_argument("--shorts", default="", help="예: 1,2,3")
    ap.add_argument("--publish-at", help="한국 시간 예약 공개. 예: 2026-11-10T18:00 · 'next' = 다음 빈 화·금·토 18:00")
    ap.add_argument("--shorts-every", default="1d", help="쇼츠 예약 간격 (1d=하루, 6h=6시간)")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--force", action="store_true", help="이미 올린 것도 다시 올리기")
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--channel", default="", help="science = 악어새 지식창고 (환경 변수 YT_REFRESH_TOKEN_SCIENCE) · book = 책 속의 밤 (YT_REFRESH_TOKEN_BOOK)")
    ap.add_argument("--file", help="단일 영상 업로드(지식창고 쇼츠 등)")
    ap.add_argument("--queue", action="store_true", help="예약 대신 비공개로 올리고 publish_queue.json 시각에 공개 전환")
    ap.add_argument("--title")
    ap.add_argument("--desc-file")
    a = ap.parse_args()
    global CHANNEL
    CHANNEL = a.channel.upper()
    if not CHANNEL and a.episode and "channel3" in Path(a.episode).resolve().parts:   # 12/28 3채널 에피소드는 channel3/ 아래(episode.yaml 없음)
        CHANNEL = "BOOK"; print("  채널 자동 선택: 책 속의 밤 (channel3/)")
    if CHANNEL == "BOOK" and a.episode and "channel3" not in Path(a.episode).resolve().parts:
        raise SystemExit("책 속의 밤(book) 채널에는 channel3/ 아래 에피소드만 올립니다")
    if not CHANNEL and a.episode:   # 12/4: 지식창고 편을 --channel 없이 올려 주식 채널에 올라간 사고 → yaml 채널 이름으로 자동 선택
        import yaml as _y
        _ep = Path(a.episode); _ep = _ep if _ep.is_dir() else Path("episodes") / a.episode
        _nm = ((_y.safe_load((_ep / "episode.yaml").read_text(encoding="utf-8")) or {}).get("channel") or {}).get("name", "")
        if "지식창고" in str(_nm) or "은밀한" in str(_nm):   # 12/26 지식 채널명 변경(은밀한 상식)
            CHANNEL = "SCIENCE"; print("  채널 자동 선택: 악어새 지식창고 (yaml channel.name)")
    if a.file:
        when = dt.datetime.fromisoformat(a.publish_at).replace(tzinfo=KST) if a.publish_at else None
        desc = Path(a.desc_file).read_text(encoding="utf-8") if a.desc_file else ""
        tok = access_token()
        vid, privacy = upload_video(tok, a.file, a.title, desc, [], when)
        print(f"  ✔ 업로드 → https://youtu.be/{vid} ({privacy})")
        return

    if a.check:
        tok = access_token()
        me = call("GET", f"{API}/youtube/v3/channels?part=snippet,statistics,status&mine=true", tok)
        for c in me.get("items", []):
            print("채널:", c["snippet"]["title"], c["snippet"].get("customUrl", ""), "· 구독자", c["statistics"].get("subscriberCount"))
        print("인증 OK")
        return

    ep_dir = Path(a.episode).resolve()
    shorts = [int(x) for x in a.shorts.split(",") if x.strip()]
    all_log = load_log()
    if a.publish_at == "next" and CHANNEL == "BOOK":
        when = next_book_slot(all_log)
    elif a.publish_at == "next":
        when = next_slot(all_log)
    else:
        when = dt.datetime.fromisoformat(a.publish_at).replace(tzinfo=KST) if a.publish_at else None
    items, out = plan(ep_dir, a.long, shorts, when, parse_every(a.shorts_every))
    log = all_log.setdefault(log_key(ep_dir), {})
    for it in items:  # 12/6: 빈 제목('unknown') · 빈 설명 업로드 방지
        if not it["title"].strip() or (it["key"] == "long" and len(it["desc"].strip()) < 200):
            raise SystemExit(f"[{it['key']}] 제목 또는 설명란이 비어 있습니다 → out/<ep>/설명란.txt 먼저 채우기 (tools/fill_desc.py)")
        mark = " (이미 올림)" if it["key"] in log and not a.force else ""
        print(f"[{it['key']}] {it['title']}{mark}")
        print(f"    파일 {it['file'].name} · 공개 {it['publish_at'].strftime('%m/%d %H:%M KST') if it['publish_at'] else '비공개(수동 공개)'}"
              f"{' · 썸네일 ' + it['thumb'].name if it['thumb'] else ''}{' · 자막' if it['srt'] else ''}")
    if CHANNEL == "BOOK":
        book_check(items)
    if a.dry_run:
        return
    tok = access_token()
    for it in items:
        if it["key"] in log and not a.force:
            continue
        vid, privacy = upload_video(tok, it["file"], it["title"], it["desc"], it["tags"], None if a.queue else it["publish_at"], it.get("category", "27"))
        if a.queue and it["publish_at"]:
            import publish_queue as PQ
            PQ.add(QUEUE_NAME.get(CHANNEL, "stock"), vid, it["publish_at"].strftime("%Y-%m-%dT%H:%M"), f"{log_key(ep_dir)} {it['key']}")
        print(f"  ✔ {it['key']} 업로드 → https://youtu.be/{vid} ({privacy})")
        if it["thumb"] and it["thumb"].exists():
            try:
                set_thumbnail(tok, vid, it["thumb"])
                print("    썸네일 OK")
            except RuntimeError as e:
                print("    썸네일 실패:", e)
        if it["srt"] and it["srt"].exists():
            try:
                add_captions(tok, vid, it["srt"])
                print("    자막 OK")
            except RuntimeError as e:
                print("    자막 실패:", e)
        if it.get("playlist"):   # 12/6: yaml엔 이름 → *_playlists.json 으로 ID 찾기 · 실패해도 업로드 기록은 남김(중복 업로드 방지)
            try:
                pm = json.loads((ROOT / PLAYLIST_FILE.get(CHANNEL, "stock_playlists.json")).read_text())
                add_to_playlist(tok, vid, pm.get(it["playlist"], it["playlist"]))
            except Exception as e:
                print("    재생목록 실패:", str(e)[:120])
        log[it["key"]] = {"id": vid, "title": it["title"], "at": dt.datetime.now(KST).isoformat(),
                          "publish_at": it["publish_at"].isoformat() if it["publish_at"] else None}
        LOG_PATH.write_text(json.dumps(all_log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
