import os

# project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# data directory
DATA_DIR = os.path.join(BASE_DIR, "data")
os.makedirs(DATA_DIR, exist_ok=True)

# file paths
ACCOUNTS_FILE = os.path.join(DATA_DIR, "accounts.json")
KEY_FILE = os.path.join(DATA_DIR, "crypto.key")
THEME_FILE = os.path.join(DATA_DIR, "theme_mode.json")