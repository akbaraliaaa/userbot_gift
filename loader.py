import os
from pathlib import Path
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent
env_path = BASE_DIR / ".env"

load_dotenv(dotenv_path=env_path)

SESSION_ACCOUNTS = {}

index = 1
empty_count = 0

while True:
    name = os.getenv(f"ACCOUNT_{index}_NAME")
    api_id = os.getenv(f"ACCOUNT_{index}_API_ID")
    api_hash = os.getenv(f"ACCOUNT_{index}_API_HASH")
    session_str = os.getenv(f"ACCOUNT_{index}_SESSION")

    # Gar 3 ta asosiy ma'lumot ham bo'sh bo'lsa
    if not name and not api_id and not api_hash:
        empty_count += 1
        index += 1
        if empty_count >= 5:  # Ketma-ket 5 ta bo'sh kelsa sikl to'xtaydi
            break
        continue

    empty_count = 0

    if name and api_id and api_hash:
        try:
            api_id = int(api_id)
            # Tuple: (api_id, api_hash, session_str)
            SESSION_ACCOUNTS[name] = (api_id, api_hash, session_str)
        except ValueError:
            print(f"⚠️ ACCOUNT_{index}_API_ID son emas!")

    index += 1


if __name__ == "__main__":
    print(f"✅ Loader: {len(SESSION_ACCOUNTS)} ta profil topildi.")
