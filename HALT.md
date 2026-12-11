# Stopping everything

Fastest first:
1. GitHub -> each repo -> Actions -> disable the `kesho-wake` and `kesho-guardian` workflows.
2. Revoke the tokens of `kesho-bot` and `kesho-guardian` (GitHub settings -> Developer settings).
3. Sign a HALT heartbeat and push it here (every wake-up afterwards refuses to run):
   `python tools/sign_heartbeat.py --repo ../kesho --key ~/.kesho/control.key --halt --out heartbeat.json && git add heartbeat.json && git commit -m halt && git push`
4. Do nothing: the heartbeat expires within 7 days and both systems stop on their own.

To resume: sign a normal heartbeat (without --halt) and push it.
