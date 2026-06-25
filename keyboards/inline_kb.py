from aiogram.utils.keyboard import InlineKeyboardBuilder

def categories_kb(categories):
    builder = InlineKeyboardBuilder()
    for cat in categories:
        builder.button(text=cat, callback_data=f"cat:{cat}")
    builder.adjust(2)
    return builder.as_markup()

def products_kb(category, products):
    builder = InlineKeyboardBuilder()
    for prod in products:
        builder.button(text=prod, callback_data=f"prod:{category}:{prod}")
    builder.button(text="⬅️ ORQAGA", callback_data="back_to_cats")
    builder.adjust(1)
    return builder.as_markup()

def buy_kb(category, prod_name):
    builder = InlineKeyboardBuilder()
    builder.button(text="❤️ LIKE", callback_data=f"like:{prod_name}")
    builder.button(text="🛒 SAVATCHA", callback_data=f"add:{prod_name}")
    builder.button(text="⬅️ ORQAGA", callback_data=f"cat:{category}")
    builder.adjust(2, 1)
    return builder.as_markup()

def locations_kb():
    builder = InlineKeyboardBuilder()
    builder.button(text="📍 Chilonzor", callback_data="loc_chilonzor")
    builder.button(text="📍 Yunusobod", callback_data="loc_yunusobod")
    builder.adjust(1)
    return builder.as_markup()
