import os

from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, FSInputFile

from database.furniture_db import MEBEL_DB
from keyboards import inline_kb
from keyboards.default_kb import main_menu

router = Router()

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ═══════════════════════════════════════════════════════════════════════════════
# Katalog
# ═══════════════════════════════════════════════════════════════════════════════

@router.message(F.text == "🪑 KATALOG")
async def show_categories(message: Message):
    await message.answer(
        "🪑 <b>Kategoriyani tanlang:</b>",
        reply_markup=inline_kb.categories_kb(MEBEL_DB.keys()),
        parse_mode="HTML"
    )


@router.callback_query(F.data.startswith("cat:"))
async def show_products(callback: CallbackQuery):
    cat = callback.data.split(":")[1]
    if cat not in MEBEL_DB:
        await callback.answer("Kategoriya topilmadi!", show_alert=True)
        return

    prods = MEBEL_DB[cat].keys()
    await callback.message.edit_text(
        f"✨ <b>{cat}</b> bo'limi:",
        reply_markup=inline_kb.products_kb(cat, prods),
        parse_mode="HTML"
    )
    await callback.answer()


@router.callback_query(F.data.startswith("prod:"))
async def product_info(callback: CallbackQuery):
    parts = callback.data.split(":")
    if len(parts) < 3:
        await callback.answer("Xato!", show_alert=True)
        return

    cat = parts[1]
    prod = parts[2]

    if cat not in MEBEL_DB or prod not in MEBEL_DB[cat]:
        await callback.answer("Mahsulot topilmadi!", show_alert=True)
        return

    info = MEBEL_DB[cat][prod]
    caption = (
        f"🛋 <b>{prod}</b>\n\n"
        f"💰 Narxi: <b>{info['price']} so'm</b>\n\n"
        f"📝 {info['desc']}"
    )

    image_path = os.path.join(BASE_DIR, info["image"])

    await callback.message.delete()

    if os.path.exists(image_path):
        try:
            photo = FSInputFile(image_path)
            await callback.message.answer_photo(
                photo=photo,
                caption=caption,
                reply_markup=inline_kb.buy_kb(cat, prod),
                parse_mode="HTML"
            )
            await callback.answer()
            return
        except Exception:
            pass

    # Agar rasm topilmasa — matn
    await callback.message.answer(
        caption,
        reply_markup=inline_kb.buy_kb(cat, prod),
        parse_mode="HTML"
    )
    await callback.answer()


# ═══════════════════════════════════════════════════════════════════════════════
# Orqaga
# ═══════════════════════════════════════════════════════════════════════════════

@router.callback_query(F.data == "back_to_cats")
async def back_to_cats(callback: CallbackQuery):
    await callback.message.edit_text(
        "🪑 <b>Kategoriyani tanlang:</b>",
        reply_markup=inline_kb.categories_kb(MEBEL_DB.keys()),
        parse_mode="HTML"
    )
    await callback.answer()


# ═══════════════════════════════════════════════════════════════════════════════
# Like va Savat
# ═══════════════════════════════════════════════════════════════════════════════

@router.callback_query(F.data.startswith("like:"))
async def like_product(callback: CallbackQuery):
    prod = callback.data.split(":")[1]
    await callback.answer(f"❤️ {prod} saqlandi!")


@router.callback_query(F.data.startswith("add:"))
async def add_to_cart(callback: CallbackQuery):
    prod = callback.data.split(":")[1]
    await callback.answer(f"🛒 {prod} savatga qo'shildi!")


# ═══════════════════════════════════════════════════════════════════════════════
# Manzil
# ═══════════════════════════════════════════════════════════════════════════════

@router.message(F.text == "📍 MANZILIMIZ")
async def show_locations(message: Message):
    await message.answer(
        "📍 <b>Filiallarimiz:</b>\n\nFilialni tanlang 👇",
        reply_markup=inline_kb.locations_kb(),
        parse_mode="HTML"
    )


@router.callback_query(F.data == "loc_chilonzor")
async def loc_chilonzor(callback: CallbackQuery):
    await callback.message.answer_location(41.2825, 69.2135)
    await callback.message.answer("📍 <b>Chilonzor filiali</b>\nIsh vaqti: 09:00–21:00", parse_mode="HTML")
    await callback.answer()


@router.callback_query(F.data == "loc_yunusobod")
async def loc_yunusobod(callback: CallbackQuery):
    await callback.message.answer_location(41.3547, 69.2848)
    await callback.message.answer("📍 <b>Yunusobod filiali</b>\nIsh vaqti: 09:00–21:00", parse_mode="HTML")
    await callback.answer()


# ═══════════════════════════════════════════════════════════════════════════════
# Yordam
# ═══════════════════════════════════════════════════════════════════════════════

@router.message(F.text == "🆘 YORDAM")
async def help_info(message: Message):
    await message.answer(
        "<b>🆘 YORDAM VA SAVOL-JAVOB</b>\n\n"
        "<b>❓ Mebellarga kafolat bormi?</b>\n"
        "✅ Ha, 1 yildan 3 yilgacha rasmiy kafolat.\n\n"
        "<b>❓ To'lov qanday?</b>\n"
        "💳 Naqd, karta, muddatli to'lov (6-12 oy)\n\n"
        "<b>❓ Almashtirib berish mumkinmi?</b>\n"
        "🔄 3 kun ichida almashtirib beramiz.\n\n"
        "<b>👨‍💻 Muammo bo'lsa:</b>\n"
        "/start buyrug'ini bering yoki @mebel_admin ga yozing.",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# ═══════════════════════════════════════════════════════════════════════════════
# Bog'lanish
# ═══════════════════════════════════════════════════════════════════════════════

@router.message(F.text == "📞 BOG'LANISH")
async def contact_handler(message: Message):
    await message.answer(
        "<b>📞 BIZ BILAN ALOQA</b>\n\n"
        "📍 <b>Bosh ofis:</b> Toshkent, Chilonzor tumani\n"
        "☎️ <b>Call-center:</b> +998 71 200 00 00\n"
        "📱 <b>Telegram:</b> @mebel_admin\n"
        "📸 <b>Instagram:</b> @mebel_uz\n"
        "🌐 <b>Sayt:</b> mebel.uz\n\n"
        "🕐 Ish vaqti: Du-Sha 09:00–21:00",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# ═══════════════════════════════════════════════════════════════════════════════
# Yetkazib berish
# ═══════════════════════════════════════════════════════════════════════════════

@router.message(F.text == "🚛 YETKAZIB BERISH")
async def delivery_info(message: Message):
    await message.answer(
        "<b>🚛 YETKAZIB BERISH XIZMATI</b>\n\n"
        "🏙 <b>Toshkent shahri:</b>\n"
        "• 2 mln so'mdan yuqori — <b>BEPUL</b>\n"
        "• Undan kam — 50,000 so'm\n"
        "• 24 soat ichida (09:00–21:00)\n\n"
        "🇺🇿 <b>Viloyatlararo:</b>\n"
        "• Markaz shaharlarga — 2-3 ish kuni\n"
        "• BTS, Fargo kuryerlik xizmatlari\n\n"
        "🛠 <b>O'rnatish (bepul):</b>\n"
        "• Toshkent ichida — mutaxassis yuboriladi\n"
        "• Viloyatlarda — kelishilgan holda",
        reply_markup=main_menu(),
        parse_mode="HTML"
    )


# ═══════════════════════════════════════════════════════════════════════════════
# Noma'lum xabar
# ═══════════════════════════════════════════════════════════════════════════════

@router.message()
async def unknown(message: Message):
    await message.answer(
        "🤔 Tushunmadim. Menyudan foydalaning yoki /start yozing.",
        reply_markup=main_menu()
    )
