"""(12/12 사용자: 화면에 거의 변화 없이 독백 10초 → 지루함) 렌더된 영상에서 '화면이 멈춘 구간'을 찾는다.
python3 tools/static_check.py out/<ep>/video.mp4 [초=5]
0.5초 간격 프레임(저해상도 회색) 차이가 아주 작은 상태가 N초 이상 이어지면 보고. 자막만 바뀌는 건 아래 15%를 잘라 무시."""
import subprocess, sys
import numpy as np
path = sys.argv[1]; lim = float(sys.argv[2]) if len(sys.argv) > 2 else 5.0
W, H, step = 192, 108, 0.5
raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={1/step},scale={W}:{H},format=gray", "-f", "rawvideo", "-"],
                     capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W)[:, : int(H * 0.82)].astype(np.int16)
df = np.abs(np.diff(fr, axis=0))
n, h, w = df.shape
blk = df[:, : h // 8 * 8, : w // 12 * 12].reshape(n, 8, h // 8, 12, w // 12).mean(axis=(2, 4))   # 8×12 칸
still = blk.max(axis=(1, 2)) < 4.0   # 어느 한 칸이라도 눈에 띄게 바뀌면 '움직임'
runs, s = [], None
for i, v in enumerate(list(still) + [False]):
    if v and s is None: s = i
    if not v and s is not None:
        if (i - s) * step >= lim: runs.append((s * step, i * step))
        s = None
for a, b in runs:
    print(f"멈춘 화면 {int(a//60)}:{a%60:04.1f} ~ {int(b//60)}:{b%60:04.1f} ({b-a:.1f}초)")
print(f"점검 끝 · {len(runs)}곳 (기준 {lim}초 · 프레임 {len(fr)}장)")
