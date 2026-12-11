"""Run ONCE on your own device. Never run this in CI or give the private key to KESHO.

  python keygen.py ~/.kesho/control.key
Writes the PRIVATE key (mode 600) and prints the PUBLIC key for governance/control_pubkey.txt in the main repo.
Needs only:  pip install cryptography
"""
import base64
import os
import stat
import sys

from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey

if len(sys.argv) != 2:
    sys.exit(__doc__)
path = os.path.expanduser(sys.argv[1])
if os.path.exists(path):
    sys.exit(f"refusing to overwrite {path}")
os.makedirs(os.path.dirname(path), exist_ok=True)
key = Ed25519PrivateKey.generate()
priv = key.private_bytes(serialization.Encoding.Raw, serialization.PrivateFormat.Raw, serialization.NoEncryption())
pub = key.public_key().public_bytes(serialization.Encoding.Raw, serialization.PublicFormat.Raw)
with open(path, "w") as fh:
    fh.write(base64.b64encode(priv).decode())
os.chmod(path, stat.S_IRUSR | stat.S_IWUSR)
print("private key written to", path, "(keep it off every server)")
print("PUBLIC KEY:", base64.b64encode(pub).decode())
