import os
import logging
from aiogram import Bot, Dispatcher, Router
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, ReplyKeyboardMarkup, KeyboardButton, WebAppInfo
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("upcase-bot")

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "").strip()
router = Router()

def main_keyboard():
    if not WEBAPP_URL.startswith("https://"):
        return None
    return ReplyKeyboardMarkup(
        keyboard=[[KeyboardButton(text="Играть в UPCASE", web_app=WebAppInfo(url=WEBAPP_URL))]],
        resize_keyboard=True,
        is_persistent=True,
        input_field_placeholder="Открыть UPCASE"
    )

@router.message(CommandStart())
async def start(message: Message):
    kb = main_keyboard()
    if kb:
        await message.answer(
            "Добро пожаловать в <b>UPCASE</b>!\n\n"
            "Открывай кейсы, собирай коллекцию и испытывай предметы в апгрейдах.\n"
            "Нажми кнопку ниже, чтобы запустить игру.",
            reply_markup=kb
        )
    else:
        await message.answer(
            "Бот UPCASE запущен. Для подключения игры добавь переменную "
            "<code>WEBAPP_URL</code> с HTTPS-адресом сайта."
        )

@router.message(Command("app"))
async def app_command(message: Message):
    kb = main_keyboard()
    if kb:
        await message.answer("Запускай UPCASE:", reply_markup=kb)
    else:
        await message.answer("Сначала настрой WEBAPP_URL (HTTPS) в переменных окружения.")

@router.message()
async def fallback(message: Message):
    await message.answer("Чтобы открыть игру, отправь /start или нажми «Играть в UPCASE».")

async def main():
    if not TOKEN:
        raise RuntimeError("BOT_TOKEN environment variable is required")
    bot = Bot(TOKEN, default=DefaultBotProperties(parse_mode=ParseMode.HTML))
    dp = Dispatcher()
    dp.include_router(router)
    await dp.start_polling(bot, allowed_updates=dp.resolve_used_update_types())

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())
