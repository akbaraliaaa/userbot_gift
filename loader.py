import os
from dotenv import load_dotenv

# .env faylidagi o'zgaruvchilarni tizimga yuklaymiz
load_dotenv()

SESSION_ACCOUNTS = {}

index = 1
while True:
    # Ketma-ket ACCOUNT_1, ACCOUNT_2 ... o'zgaruvchilarini izlaymiz
    name = os.getenv(f"ACCOUNT_{index}_NAME")
    api_id = os.getenv(f"ACCOUNT_{index}_API_ID")
    api_hash = os.getenv(f"ACCOUNT_{index}_API_HASH")

    # Agar ushbu indeksdagi ma'lumotlar tugasa, siklni to'xtatamiz
    if not name or not api_id or not api_hash:
        break

    # API_ID ni integer (butun son) ko'rinishiga o'tkazamiz
    try:
        api_id = int(api_id)
    except ValueError:
        print(f"⚠️ Warning: ACCOUNT_{index}_API_ID son emas!")

    # Lug'atga qo'shamiz
    SESSION_ACCOUNTS[name] = (api_id, api_hash)

    index += 1


# # Tekshirish uchun (ushbu fayl to'g'ridan-to me'moriy ishga tushirilganda)
# if __name__ == "__main__":
#     print("Yuklangan akkauntlar:")
#     for name, (a_id, a_hash) in SESSION_ACCOUNTS.items():
#         print(f" - {name}: ({a_id}, '{a_hash}')")
