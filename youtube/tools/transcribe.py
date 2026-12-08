"""무료 받아쓰기 (faster-whisper, CPU · 비용 0)
  python3 tools/transcribe.py <영상.mp4> [--model small|medium] [--lang en]
출력: 같은 폴더(또는 out/transcripts/)에 <이름>.srt · <이름>.txt (타임코드 포함)
- PyAV 버전 충돌 회피: ffmpeg로 16kHz 모노 디코딩 후 numpy 배열로 전달
- 모델 캐시: assets/whisper/
"""
import argparse
import subprocess
import time
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel

ROOT = Path(__file__).resolve().parents[1]
CACHE = ROOT / "assets" / "whisper"
OUTDIR = ROOT / "out" / "transcripts"


def ts(t, sep=","):
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d}{sep}{int((s % 1) * 1000):03d}"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--model", default="small")
    ap.add_argument("--lang", default=None)
    a = ap.parse_args()
    src = Path(a.src)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-f", "s16le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    m = WhisperModel(a.model, device="cpu", compute_type="int8", cpu_threads=4, download_root=str(CACHE))
    t0 = time.time()
    segs, info = m.transcribe(audio, language=a.lang, vad_filter=True, word_timestamps=False)
    OUTDIR.mkdir(parents=True, exist_ok=True)
    srt, txt = [], []
    for i, s in enumerate(segs, 1):
        srt.append(f"{i}\n{ts(s.start)} --> {ts(s.end)}\n{s.text.strip()}\n")
        txt.append(f"[{ts(s.start, '.')[:8]}] {s.text.strip()}")
        if i % 50 == 0:
            print(f"  {ts(s.end, '.')[:8]} / {ts(info.duration, '.')[:8]}", flush=True)
    stem = OUTDIR / src.stem
    stem.with_suffix(".srt").write_text("\n".join(srt), encoding="utf-8")
    stem.with_suffix(".txt").write_text("\n".join(txt), encoding="utf-8")
    print(f"done lang={info.language} dur={info.duration:.0f}s took={time.time() - t0:.0f}s → {stem}.srt/.txt")


if __name__ == "__main__":
    main()
