import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

# 1. Bot tokeningizni kiriting
TOKEN = "7291191398:AAH_XXXXXXXXXXXXX" # Bu yerga BotFather bergan tokenni qo'ying

dp = Dispatcher()

# GitHub profilingiz asosida link bazasi
BASE_URL = "https://raw.githubusercontent.com/11111111111111118/-t.me-alixon_portfolio_bot/main/Sertifikatlarim"

# 2. Sertifikatlar menyusi
def cert_menu():
    buttons = [
        [InlineKeyboardButton(text="🐍 Django asoslari (100 ball)", url=f"{BASE_URL}/Qosimov%20Alixon--.pdf")],
        [InlineKeyboardButton(text="🛡 Kiberxavfsizlik (80 ball)", url=f"{BASE_URL}/5%20million%20dasturchi/80%20%20KIBERXAVFSIZLIK%20ASOSLARI.pdf")],
        [InlineKeyboardButton(text="🤖 Amaliy Sun'iy intellekt", url=f"{BASE_URL}/5%20million%20dasturchi/Amaliy%20Sun'iyintellekt.pdf")],
        [InlineKeyboardButton(text="🌐 Frontend (100 ball)", url=f"{BASE_URL}/5%20million%20dasturchi/Frontend.pdf")],
        [InlineKeyboardButton(text="🏆 Eng tezkor texnik (TerDU)", url=f"{BASE_URL}/TerDU%20Eng%20tezkor%20texnik.PDF")],
        [InlineKeyboardButton(text="👨‍💻 Men haqimda", callback_data="about")]
    ]
    return InlineKeyboardMarkup(inline_keyboard=buttons)

@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer(
        f"Assalomu alaykum, {message.from_user.full_name}!\n"
        "Alixon Qosimovning portfolio botiga xush kelibsiz.\n"
        "Sertifikatlarni ko'rish uchun quyidagilarni tanlang:",
        reply_markup=cert_menu()
    )

@dp.callback_query(F.data == "about")
async def about(callback: types.CallbackQuery):
    info = (
        "👤 **Muallif:** Alixon Qosimov\n"
        "🎓 **O'qish:** Termiz Davlat Universiteti (KI-223 guruh)\n"
        "💻 **Kasbi:** Kompyuter xizmatlari mutaxassisi\n"
        "🛠 **Texnologiyalar:** Django, Python, Arduino, Data Recovery"
    )
    await callback.message.answer(info, parse_mode="Markdown")
    await callback.answer()

async def main():
    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    asyncio.run(main())
