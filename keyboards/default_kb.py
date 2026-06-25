from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

def main_menu():
    kb = [
        [KeyboardButton(text="🪑 KATALOG")],
        [KeyboardButton(text="📞 BOG'LANISH"), KeyboardButton(text="📍 MANZILIMIZ")],
        [KeyboardButton(text="🚛 YETKAZIB BERISH"), KeyboardButton(text="🆘 YORDAM")]
    ]
    return ReplyKeyboardMarkup(keyboard=kb, resize_keyboard=True)
