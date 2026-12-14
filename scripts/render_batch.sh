#!/bin/bash
# 批量渲染: render_batch.sh <批次名> <sample:seconds 列表>
cd "$(dirname "$0")/.." || exit 1
BATCH=$1; shift
: > "_render_${BATCH}.log"
for spec in "$@"; do
  sid="${spec%%:*}"; sec="${spec##*:}"
  echo "[$(date +%H:%M:%S)] START $sid ${sec}s" >> "_render_${BATCH}.log"
  if [ -f "$sid/video.mp4" ]; then
    # 已有成品则跳过
    echo "[$(date +%H:%M:%S)] SKIP $sid (exists)" >> "_render_${BATCH}.log"
    continue
  fi
  node render_pipe.js "$BATCH" "$sid" "$sec" 24 >> "_render_${BATCH}.log" 2>&1
  rc=$?
  echo "[$(date +%H:%M:%S)] DONE $sid rc=$rc" >> "_render_${BATCH}.log"
done
echo "[$(date +%H:%M:%S)] BATCH $BATCH COMPLETE" >> "_render_${BATCH}.log"
