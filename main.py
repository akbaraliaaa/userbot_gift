import os
import asyncio
from telethon import TelegramClient, events
from loader import SESSION_ACCOUNTS

SOURCE = "gift_satellite_bot"
DESTINATION = "bchcb"

clients = []


def register_handler(client, account_name):
    @client.on(events.NewMessage(from_users=SOURCE))
    async def handler(event):
        try:
            # Asl xabarni forward qilish
            forwarded = await client.forward_messages(
                entity=DESTINATION,
                messages=event.message
            )

            # KeyboardButtonWebView URL larini yig'ish
            urls = []

            markup = event.message.reply_markup
            if markup:
                for row in markup.rows:
                    for btn in row.buttons:
                        url = getattr(btn, "url", None)
                        if url:
                            urls.append(url)

            # URL larni reply qilib yuborish
            if urls:
                await client.send_message(
                    DESTINATION,
                    "\n".join(urls),
                    reply_to=forwarded.id,
                    link_preview=False
                )

            print(f"[{account_name}] ✅ Forward qilindi")

        except Exception as e:
            print(f"[{account_name}] ❌ {e}")


async def start_client(account_name, api_id, api_hash):

    # Sessions papkasi mavjudligini tekshiramiz va session yo'lini hosil qilamiz
    session_path = os.path.join("sessions", account_name)

    print("\n" + "=" * 70)
    print(f"Profil   : {account_name}")
    print(f"Session  : {session_path}.session")
    print(f"API_ID   : {api_id}")
    print("=" * 70)

    # TelegramClient ga session nomini emas, uning 'sessions/' ichidagi yo'lini beramiz
    client = TelegramClient(
        session_path,
        api_id,
        api_hash
    )

    try:
        print(f"\n>>> Agar hozir 'Please enter your phone (or bot token):' chiqsa, LOGIN qilinadigan profil: {account_name}\n")

        await client.start()

        me = await client.get_me()

        print(f"✅ {account_name} ({me.first_name}) ishga tushdi")

        register_handler(client, account_name)

        clients.append(client)

    except Exception as e:
        print(f"\n❌ {account_name} xatolik:")
        print(type(e).__name__)
        print(e)

async def main():

    print(f"Jami {len(SESSION_ACCOUNTS)} ta profil tekshiriladi.\n")

    # Ketma-ket ishga tushirish
    for account_name, (api_id, api_hash) in SESSION_ACCOUNTS.items():
        await start_client(account_name, api_id, api_hash)

    print(f"\n✅ Jami {len(clients)} ta profil muvaffaqiyatli ishga tushdi.\n")

    # Barcha clientlarni ishlatib turish
    await asyncio.gather(
        *[client.run_until_disconnected() for client in clients]
    )


if __name__ == "__main__":
    asyncio.run(main())