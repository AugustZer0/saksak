import hmac

from pwdlib import PasswordHash
from pwdlib.hashers.argon2 import Argon2Hasher
from cryptography.fernet import Fernet

from core.config import settings

# 설정 및 상수
FERNET_KEY = settings.FERNET_KEY.get_secret_value()
HMAC_SECRET = settings.HMAC_SECRET.get_secret_value()

# 해시/암호화 도구
password_hasher = PasswordHash((Argon2Hasher(),))
cipher_suite = Fernet(FERNET_KEY.encode("utf-8"))

# --- 비밀번호 관련 ---
def hash_password(plain_password: str) -> str:
    return password_hasher.hash(plain_password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return password_hasher.verify(plain_password, hashed_password)

# --- 전화번호 관련 ---
# 암호화
def encrypt_phone(plain_phone: str) -> str:
    return cipher_suite.encrypt(plain_phone.encode()).decode()

def decrypt_phone(encrypted_phone: str) -> str:
    return cipher_suite.decrypt(encrypted_phone.encode()).decode()

# 해싱
def hash_phone(plain_phone: str) -> str:
    return hmac.new(HMAC_SECRET.encode(), plain_phone.encode(), "sha256").hexdigest()