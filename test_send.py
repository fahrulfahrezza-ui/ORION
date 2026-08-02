import asyncio
from telegram import Bot

TOKEN = "8734613347:AAGLEvXPBEqdecta-lXABPw68hHyD9RLGK4"

async def main():
    bot = Bot(TOKEN)

    me = await bot.get_me()
    print(me)

    await bot.send_message(
        chat_id=6017747962,
        text="TEST DARI PYTHON"
    )

asyncio.run(main())