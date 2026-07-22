import asyncio
from telethon import TelegramClient, events
from telethon.sessions import StringSession
from loader import SESSION_ACCOUNTS

SOURCE = "gift_satellite_bot"
DESTINATION = "bchcb"

clients = []


def register_handler(client, account_name):
    @client.on(events.NewMessage(from_users=SOURCE))
    async def handler(event):
        try:
            forwarded = await client.forward_messages(
                entity=DESTINATION, messages=event.message
            )

            urls = []
            markup = event.message.reply_markup
            if markup:
                for row in markup.rows:
                    for btn in row.buttons:
                        url = getattr(btn, "url", None)
                        if url:
                            urls.append(url)

            if urls:
                await client.send_message(
                    DESTINATION,
                    "\n".join(urls),
                    reply_to=forwarded.id,
                    link_preview=False,
                )

            print(f"[{account_name}] ✅ Forward qilindi")

        except Exception as e:
            print(f"[{account_name}] ❌ {e}")


async def start_client(account_name, api_id, api_hash, session_str):
    if not session_str:
        print(f"⚠️ {account_name} uchun StringSession topilmadi, o'tkazib yuborildi.")
        return

    print(f"⚡️ {account_name} ishga tushirilmoqda...")

    # StringSession yordamida faylsiz xotiraning o'zida ulanamiz
    client = TelegramClient(StringSession(session_str), api_id, api_hash)

    try:
        await client.start()
        me = await client.get_me()

        print(f"✅ {account_name} ({me.first_name}) muvaffaqiyatli ishga tushdi")
        register_handler(client, account_name)
        clients.append(client)

    except Exception as e:
        print(f"❌ {account_name} xatolik: {e}")


async def main():
    print(f"Jami {len(SESSION_ACCOUNTS)} ta profil tekshiriladi...\n")

    for account_name, (api_id, api_hash, session_str) in SESSION_ACCOUNTS.items():
        await start_client(account_name, api_id, api_hash, session_str)

    print(f"\n✅ Jami {len(clients)} ta profil faol rejimda ishlayapti.\n")

    if clients:
        await asyncio.gather(*[client.run_until_disconnected() for client in clients])


if __name__ == "__main__":
    asyncio.run(main())
