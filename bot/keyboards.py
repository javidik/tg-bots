"""
Keyboard layouts for the school assignment automation bot.
"""

from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, ReplyKeyboardMarkup, KeyboardButton
from aiogram.utils.keyboard import ReplyKeyboardBuilder


def get_main_menu_keyboard():
    """Get the main menu keyboard with all available options."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="📝 Сделать проект"))
    builder.add(KeyboardButton(text="📚 Конспекты"))
    builder.add(KeyboardButton(text="📊 Презентации"))
    builder.add(KeyboardButton(text="✍️ Эссе/мини‑рефераты"))
    builder.add(KeyboardButton(text=".CV Резюме/мотивационные письма"))
    builder.add(KeyboardButton(text="❓ Как это работает"))
    builder.add(KeyboardButton(text="📞 Поддержка"))
    
    builder.adjust(2)  # 2 buttons per row
    
    return builder.as_markup(resize_keyboard=True)


def get_class_selection_keyboard():
    """Get keyboard for class selection (9, 10, 11)."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="9 класс"))
    builder.add(KeyboardButton(text="10 класс"))
    builder.add(KeyboardButton(text="11 класс"))
    builder.add(KeyboardButton(text="Другой класс"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_subject_selection_keyboard():
    """Get keyboard for subject selection with popular subjects and 'Other' option."""
    builder = ReplyKeyboardBuilder()
    
    # Popular subjects
    popular_subjects = [
        "Математика", "Русский язык", "Литература", "История", 
        "Обществознание", "Биология", "Химия", "Физика", 
        "Информатика", "Английский язык", "География", "Другой предмет"
    ]
    
    for subject in popular_subjects:
        builder.add(KeyboardButton(text=subject))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_work_type_keyboard():
    """Get keyboard for work type selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="Проект/исследование"))
    builder.add(KeyboardButton(text="Доклад/реферат"))
    builder.add(KeyboardButton(text="Презентация"))
    builder.add(KeyboardButton(text="Комплекс: проект + презентация"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_volume_selection_keyboard():
    """Get keyboard for volume selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="до 5 страниц"))
    builder.add(KeyboardButton(text="5–10 страниц"))
    builder.add(KeyboardButton(text="10–15 страниц"))
    builder.add(KeyboardButton(text="15–20 страниц"))
    builder.add(KeyboardButton(text=">20 страниц"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_deadline_selection_keyboard():
    """Get keyboard for deadline selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="3 дня"))
    builder.add(KeyboardButton(text="неделя"))
    builder.add(KeyboardButton(text="2 недели"))
    builder.add(KeyboardButton(text="Другой срок"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_urgency_selection_keyboard():
    """Get keyboard for urgency selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="Обычный"))
    builder.add(KeyboardButton(text="Срочный (+доплата)"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_tariff_selection_keyboard(tariffs_data):
    """Get keyboard for tariff selection with prices."""
    builder = InlineKeyboardBuilder()
    
    for tariff_name, tariff_info in tariffs_data.items():
        builder.add(InlineKeyboardButton(
            text=f"{tariff_info['name']} - {tariff_info['price']} ₽",
            callback_data=f"tariff_{tariff_name}"
        ))
    
    return builder.as_markup()


def get_notes_format_keyboard():
    """Get keyboard for notes format selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="Короткий"))
    builder.add(KeyboardButton(text="Подробный"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_presentation_images_keyboard():
    """Get keyboard for presentation images selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="Нужны картинки"))
    builder.add(KeyboardButton(text="Без картинок"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_resume_type_keyboard():
    """Get keyboard for resume type selection."""
    builder = ReplyKeyboardBuilder()
    
    builder.add(KeyboardButton(text="Резюме"))
    builder.add(KeyboardButton(text="Мотивационное письмо"))
    
    builder.adjust(2)
    
    return builder.as_markup(resize_keyboard=True)


def get_back_keyboard():
    """Get a simple 'Back' button keyboard."""
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="🔙 Назад"))
    return builder.as_markup(resize_keyboard=True)


def get_cancel_keyboard():
    """Get a simple 'Cancel' button keyboard."""
    builder = ReplyKeyboardBuilder()
    builder.add(KeyboardButton(text="❌ Отмена"))
    return builder.as_markup(resize_keyboard=True)