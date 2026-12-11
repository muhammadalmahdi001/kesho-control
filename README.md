# kesho-control

This tiny public repository holds ONE file that matters: `heartbeat.json`, signed by you. KESHO (the learner) and the guardian (the merger)
both read it before they do anything. No valid heartbeat means they do nothing. The bot accounts must have NO write access here.

* `tools/keygen.py` - create your signing key once, on your own device (`pip install cryptography`).
* `tools/sign_heartbeat.py` - sign a heartbeat (needs a checkout of the `kesho` repo for the governance digest: `--repo ../kesho`).
* `tools/weekly_checkin.sh` - the 30-second weekly ritual (sign, push, keep schedules alive).
* `HALT.md` - how to stop everything.

The bootstrap script (`kesho/tools/bootstrap_github.py`) signs and pushes the first heartbeat for you. After that, run the weekly check-in.
Your PRIVATE key never goes in this repository, on GitHub, or on any server.
