import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

BOT_TOKEN = "9017668342:AAHSCs0hVtt6rCK_nF0spoL-7QAFBT88X9I"
BOT_USERNAME = "@apexpanelmk9bot"
ADMIN_ID = 5416591581
ADMIN_CONTACT = "@apex_panel_store"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

def get_main_menu():
    markup = InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="🛒 Buy Now", callback_data="buy_now")],
        [InlineKeyboardButton(text="🆘 Support", callback_data="support"), InlineKeyboardButton(text="👤 My Profile", callback_data="profile")]
    ])
    return markup
@dp.message(Command("start")) async def cmd_start(message: types.Message): welcome_text = ( "Welcome to Apex Panel Store!\n\n" "Use the buttons below to explore our panels." ) await message.answer(welcome_text, reply_markup=get_main_menu()) @dp.callback_query(lambda c: c.data == "buy_now") async def process_buy_now(callback_query: types.CallbackQuery): panels = [ "DRIP CLIENT APK MOD", "PRIME HOOK APK MOD", "PATO TEAM MOD APK", "HAXXR PRO PANEL ROOT", "ROOT INVISIBLE X PANEL", "Fluorite Magic iOS Panel", "GBox Esign Certificate", "BALA MODS PRO", "X- REG PANEL NON ROOT", "ALPHA REGEDIT IOS PANEL", "IMMO BLOODY PRO", "AIM HACK ANDROID + IOS", "ZYRO PANEL NON ROOT", "ANGRY MOD ROOT PANEL", "X ONE MODS NON ROOT", "REZZX-MODS ANDROID & IOS", "SILENT CHEAT APK MOD", "ELITE HAXX ROOT PANEL", "VOLUME STEAMER PRO ROOT", "ANONYMOUS ROOT PANEL", "Silent Cheat Root Panel", "KYROX CHEATS SAFE", "SHERU COME BACK" ] keyboard = [[InlineKeyboardButton(text=panel, callback_data=f"panel_{panel}")] for panel in panels] keyboard.append([InlineKeyboardButton(text="⬅️ Back", callback_data="main_menu")]) markup = InlineKeyboardMarkup(inline_keyboard=keyboard) await callback_query.message.edit_text("Select a panel:", reply_markup=markup) @dp.callback_query(lambda c: c.data and c.data.startswith("panel_")) async def process_panel_selection(callback_query: types.CallbackQuery): panel_name = callback_query.data.split("panel_")[1] text = f"Selected: {panel_name}\n\nChoose duration and pricing options below, or watch a preview." markup = InlineKeyboardMarkup(inline_keyboard=[ [InlineKeyboardButton(text="📺 Watch Video", callback_data=f"video_{panel_name}")], [InlineKeyboardButton(text="💳 Buy via DM", url=f"https://t.me/{ADMIN_CONTACT.replace('@', '')}")], [InlineKeyboardButton(text="⬅️ Back", callback_data="buy_now")] ]) await callback_query.message.edit_text(text, reply_markup=markup) @dp.callback_query(lambda c: c.data and c.data.startswith("video_")) async def process_watch_video(callback_query: types.CallbackQuery): panel_name = callback_query.data.split("video_")[1] await callback_query.message.answer(f"Video preview for {panel_name}: [Link বসান]") @dp.callback_query(lambda c: c.data in ["support", "profile", "main_menu"]) async def process_menus(callback_query: types.CallbackQuery): if callback_query.data == "support": await callback_query.message.edit_text( f"Contact support here: {ADMIN_CONTACT}", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="⬅️ Back", callback_data="main_menu")]]) ) elif callback_query.data == "profile": await callback_query.message.edit_text( "Your Profile Details:\nStatus: Active", reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="⬅️ Back", callback_data="main_menu")]]) ) elif callback_query.data == "main_menu": await callback_query.message.edit_text( "Welcome to Apex Panel Store!", reply_markup=get_main_menu() ) async def main(): await dp.start_polling(bot) if __name__ == "__main__": asyncio.run(main())
