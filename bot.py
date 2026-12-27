import asyncio
import json
from aiogram import Bot, Dispatcher, F, types
from aiogram.filters import Command
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, WebAppInfo

TOKEN = "9133753078:AAHtvFqdX85FTGWa1Zp_RX9WWd4pnFhZ1Fg"
WEBAPP_URL = "https://udis30646-hub.github.io/shgsh_market/"

bot = Bot(token=TOKEN)
dp = Dispatcher()

known_users = set()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    uid = message.from_user.id
    from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
    kb = InlineKeyboardMarkup(
        inline_keyboard=[[InlineKeyboardButton(text="🚀 Открыть ШГШ Маркет", web_app=WebAppInfo(url=WEBAPP_URL))]]
    )
    if uid not in known_users:
        known_users.add(uid)
        await message.answer(
            "🕵️‍♂️ **Агент Гладенко // ШГШ Маркет**\n\n"
            "На старте тебе начислено **50 ⚡ Глад-коинов**.\n"
            "Нажми кнопку ниже, чтобы открыть приложение 👇",
            reply_markup=kb,
            parse_mode="Markdown"
        )
    else:
        await message.answer(
            "👋 **С возвращением в Агент Гладенко // ШГШ Маркет!**\n"
            "Удачного пользования! Открывай витрину и маркет по кнопке ниже 👇",
            reply_markup=kb,
            parse_mode="Markdown"
        )

@dp.message(F.web_app_data)
async def handle_webapp_data(message: types.Message):
    data = json.loads(message.web_app_data.data)
    if data.get("action") == "notify_buy":
        lucky_header = "🔥 **ДА ТЫ СЧАСТЛИВЧИК!** Тебе выпал редкий эксклюзив!\n\n" if data.get("lucky") else "🎉 **Покупка подтверждена!**\n\n"
        await message.answer(
            f"{lucky_header}"
            f"🃏 Карта: **{data['name']} (#{int(data['num']):03d})**\n"
            f"🎨 Фон: **{data['bg']}** (шанс {data['chance']}%)\n"
            f"💰 Списано: **{data['price']}**",
            parse_mode="Markdown"
        )
from aiogram.types import LabeledPrice, PreCheckoutQuery

@dp.pre_checkout_query()
async def process_pre_checkout(pre_checkout_query: PreCheckoutQuery):
    await bot.answer_pre_checkout_query(pre_checkout_query.id, ok=True)

@dp.message(F.successful_payment)
async def process_successful_payment(message: types.Message):
    stars_amount = message.successful_payment.total_amount
    await message.answer(
        f"💎 **Спасибо за поддержку ШГШ Маркета!**\n"
        f"Оплата на **{stars_amount} ⭐** успешно прошла. Звёзды зачислены на твой баланс!",
        parse_mode="Markdown"
    )

async def main():
    print("Бот v2.0 запущен!")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())