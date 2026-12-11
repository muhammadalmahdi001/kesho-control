"""Sign a heartbeat (or a HALT) on your own device.

  python sign_heartbeat.py --repo ../kesho --key ~/.kesho/control.key --hours 48 --out heartbeat.json
  python sign_heartbeat.py --repo ../kesho --key ~/.kesho/control.key --halt --out heartbeat.json

Then commit heartbeat.json to the CONTROL repo (the one the bot cannot write to).
Re-sign at least every ~2 days. Stop signing and KESHO stops by itself.
"""
import argparse
import json
import os
import sys

ap = argparse.ArgumentParser()
ap.add_argument("--repo", required=True, help="checkout of the main kesho repo")
ap.add_argument("--key", required=True)
ap.add_argument("--hours", type=float, default=48)
ap.add_argument("--halt", action="store_true")
ap.add_argument("--out", default="heartbeat.json")
args = ap.parse_args()

sys.path.insert(0, os.path.abspath(args.repo))
from governance.digest import governance_digest  # noqa: E402
from governance.heartbeat import sign  # noqa: E402

priv = open(os.path.expanduser(args.key)).read().strip()
doc = sign(priv, governance_digest(args.repo), hours=args.hours, halt=args.halt)
with open(args.out, "w") as fh:
    json.dump(doc, fh, indent=2)
print("wrote", args.out, "| halt =", args.halt, "| expires", doc["payload"]["expires_at"])
