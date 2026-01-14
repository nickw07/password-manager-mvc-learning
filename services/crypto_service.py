
import os
from cryptography.fernet import Fernet

from config.paths import KEY_FILE


class CryptoService:
    KEY_PATH = KEY_FILE

    def __init__(self):
        self.key = self._load_or_generate_key()
        self.fernet = Fernet(self.key)

    def _load_or_generate_key(self):
        if os.path.exists(self.KEY_PATH):
            with open(self.KEY_PATH, "rb") as f:
                return f.read()

        key = Fernet.generate_key()
        with open(self.KEY_PATH, "wb") as f:
            f.write(key)
        return key

    def encrypt(self, plain_text):
        return self.fernet.encrypt(plain_text.encode()).decode()  # convert from str to bytes (cryptography uses bytes)

    def decrypt(self, encrypted_text):
        return self.fernet.decrypt(encrypted_text.encode()).decode()  # convert from str to bytes (cryptography uses bytes)
