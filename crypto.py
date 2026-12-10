import os
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

MAGIC = b"CXPRO1"
SALT = 16
NONCE = 12
ITERATIONS = 600_000

def encrypt(data: bytes, password: str) -> bytes:
    if not password:
        raise ValueError("Password cannot be empty.")
    salt, nonce = os.urandom(SALT), os.urandom(NONCE)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32,
        salt=salt, iterations=ITERATIONS).derive(password.encode())
    return MAGIC + salt + nonce + AESGCM(key).encrypt(nonce, data, MAGIC)

def decrypt(blob: bytes, password: str) -> bytes:
    if len(blob) < len(MAGIC) + SALT + NONCE + 16 or not blob.startswith(MAGIC):
        raise ValueError("No valid CRYPHA-X PRO encrypted payload found.")
    p = len(MAGIC)
    salt, nonce = blob[p:p+SALT], blob[p+SALT:p+SALT+NONCE]
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32,
        salt=salt, iterations=ITERATIONS).derive(password.encode())
    try:
        return AESGCM(key).decrypt(nonce, blob[p+SALT+NONCE:], MAGIC)
    except Exception as exc:
        raise ValueError("Wrong password or hidden data is damaged.") from exc
