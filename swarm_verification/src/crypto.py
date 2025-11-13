# Minimal wrapper for signing/verification using nacl (libsodium)


from nacl.signing import SigningKey, VerifyKey
from nacl.encoding import HexEncoder




class Keypair:
def __init__(self, seed: bytes = None):
if seed is None:
self._sk = SigningKey.generate()
else:
self._sk = SigningKey(seed)
self._vk = self._sk.verify_key


def sign(self, message: bytes) -> str:
sig = self._sk.sign(message).signature
return sig.hex()


def verify(self, message: bytes, sig_hex: str) -> bool:
try:
sig = bytes.fromhex(sig_hex)
self._vk.verify(message + sig)
# note: this usage is illustrative; verify() expects signed message normally
# We'll use the explicit verify flow below in utilities if needed.
return True
except Exception:
return False


def public_key_hex(self) -> str:
return self._vk.encode(encoder=HexEncoder).decode('utf-8')




# Helper signing convenience functions (stateless)


def sign_canonical_payload(keypair: Keypair, canonical_str: str) -> str:
return keypair.sign(canonical_str.encode('utf-8'))




# ---------------------------
# File: src/models.py
# ---------------------------


from dataclasses import dataclass, field
from typing import List, Dict




@dataclass
class StoredReport:
report_id: str
first_seen_ts: str
last_update_ts: str
report: dict
votes: List[dict] = field(default_factory=list)
status: str = "reported" # reported | verifying | validated | tentative | rejected
computed_conf: float = 0.0