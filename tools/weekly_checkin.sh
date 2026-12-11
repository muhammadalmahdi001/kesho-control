#!/usr/bin/env bash
# Your 30-second weekly ritual. Without it, KESHO and the guardian stop by themselves (that is the point).
#   1. sign a fresh heartbeat on YOUR device
#   2. push it to the control repo
#   3. nudge the repos so GitHub does not pause their scheduled workflows after 60 quiet days
# Usage: tools/weekly_checkin.sh   (edit the three paths below once)
set -euo pipefail
KESHO_DIR="${KESHO_DIR:-$HOME/kesho}"
CONTROL_DIR="${CONTROL_DIR:-$HOME/kesho-control}"
GUARDIAN_DIR="${GUARDIAN_DIR:-$HOME/kesho-guardian}"
KEY="${KESHO_KEY:-$HOME/.kesho/control.key}"

git -C "$KESHO_DIR" pull --ff-only
python3 "$KESHO_DIR/control_repo_template/tools/sign_heartbeat.py" --repo "$KESHO_DIR" --key "$KEY" --hours 168 --out "$CONTROL_DIR/heartbeat.json"
git -C "$CONTROL_DIR" add heartbeat.json
git -C "$CONTROL_DIR" commit -m "heartbeat $(date -u +%F)" --quiet
git -C "$CONTROL_DIR" push --quiet
for d in "$GUARDIAN_DIR" "$KESHO_DIR"; do
  git -C "$d" commit --allow-empty -m "keepalive $(date -u +%F)" --quiet && git -C "$d" push --quiet || true
done
echo "heartbeat valid for 7 days. Check ALERTS in the KESHO run summary if you have a minute."
