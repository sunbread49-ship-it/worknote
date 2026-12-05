#!/bin/bash
# 렌더 대기열 실행기 (12/2 사용자: "절대 렌더 멈추는 일 없도록")
# out/render_queue.txt 한 줄 = 에피소드 폴더명. 맨 위부터 하나씩 렌더 → 성공하면 그 줄을 지움.
# 컨테이너가 재시작돼도 다시 실행하면 이어서 함(장면 · 음성은 캐시라 멈춘 곳부터).
# 이미 돌고 있으면 아무것도 안 함. 실행: setsid nohup tools/render_queue.sh >/dev/null 2>&1 &
cd "$(dirname "$0")/.."
Q=out/render_queue.txt
LOCK=out/.render_queue.pid
if [ -f "$LOCK" ] && kill -0 "$(cat $LOCK)" 2>/dev/null; then exit 0; fi
echo $$ > "$LOCK"
while [ -s "$Q" ]; do
  ep=$(head -1 "$Q" | tr -d '[:space:]')
  [ -z "$ep" ] && { sed -i '1d' "$Q"; continue; }
  log=out/$ep/render_queue.log; mkdir -p out/$ep
  timeout 7000 python3 render.py episodes/$ep > "$log" 2>&1; rc=$?
  echo "EXIT $rc $(date -u +%FT%TZ)" >> "$log"
  if [ $rc -eq 0 ]; then sed -i '1d' "$Q"; elif grep -q "하루 한도 소진" "$log"; then sleep 1800; else sleep 30; fi   # 12/3 음성 한도면 30분마다만 재시도   # 실패하면 같은 편을 다시(캐시로 이어서)
done
rm -f "$LOCK"
