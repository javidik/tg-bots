"""
Main module for the school assignment automation bot.
Implements the Telegram bot with aiogram framework.
"""

import asyncio
import logging
from typing import Dict, Any

from aiogram import Bot, Dispatcher, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.filters import CommandStart, Command
from aiogram.fsm.context import FSMContext

from config.settings import settings
from bot.states import ProjectOrderStates
from bot.keyboards import (
    get_main_menu_keyboard, 
    get_class_selection_keyboard,
    get_subject_selection_keyboard,
    get_work_type_keyboard,
    get_volume_selection_keyboard,
    get_deadline_selection_keyboard,
    get_urgency_selection_keyboard,
    get_tariff_selection_keyboard,
    get_cancel_keyboard
)
from services.pricing_service import PricingService
from services.n8n_service import N8nService


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class SchoolAssignmentBot:
    """Main class for the school assignment automation bot."""
    
    def __init__(self):
        """Initialize the bot with settings."""
        self.bot = Bot(token=settings.TELEGRAM_BOT_TOKEN)
        self.dp = Dispatcher()
        self.n8n_service = N8nService()
        
        # Register handlers
        self.register_handlers()
    
    def register_handlers(self):
        """Register all bot handlers."""
        # Start command
        self.dp.message(CommandStart())(self.start_command)
        
        # Main menu commands
        self.dp.message(F.text == "📝 Сделать проект")(self.start_project_order)
        self.dp.message(F.text == "📚 Конспекты")(self.handle_notes_order)
        self.dp.message(F.text == "📊 Презентации")(self.handle_presentation_order)
        self.dp.message(F.text == "✍️ Эссе/мини‑рефераты")(self.handle_essay_order)
        self.dp.message(F.text == ".CV Резюме/мотивационные письма")(self.handle_resume_order)
        self.dp.message(F.text == "❓ Как это работает")(self.how_it_works)
        self.dp.message(F.text == "📞 Поддержка")(self.support_request)
        
        # Status command
        self.dp.message(Command("status"))(self.check_status)
        
        # Project order flow handlers
        self.dp.message(ProjectOrderStates.waiting_for_class)(self.process_class)
        self.dp.message(ProjectOrderStates.waiting_for_subject)(self.process_subject)
        self.dp.message(ProjectOrderStates.waiting_for_work_type)(self.process_work_type)
        self.dp.message(ProjectOrderStates.waiting_for_topic)(self.process_topic)
        self.dp.message(ProjectOrderStates.waiting_for_requirements)(self.process_requirements)
        self.dp.message(ProjectOrderStates.waiting_for_volume)(self.process_volume)
        self.dp.message(ProjectOrderStates.waiting_for_deadline)(self.process_deadline)
        self.dp.message(ProjectOrderStates.waiting_for_urgency)(self.process_urgency)
        self.dp.message(ProjectOrderStates.waiting_for_contacts)(self.process_contacts)
        self.dp.message(ProjectOrderStates.confirming_order)(self.confirm_order)
        
        # Callback handlers
        self.dp.callback_query(F.data.startswith("tariff_"))(self.process_tariff_selection)
    
    async def start_command(self, message: Message, state: FSMContext):
        """Handle /start command."""
        await state.clear()
        
        welcome_text = (
            "Привет! 👋\n\n"
            "Я - бот для заказа школьных работ.\n"
            "Я помогу вам с:\n"
            "• Индивидуальными проектами и рефератами\n"
            "• Учебными конспектами\n"
            "• Презентациями\n"
            "• Эссе и мини-рефератами\n"
            "• Резюме и мотивационными письмами\n\n"
            "Выберите, что вам нужно:"
        )
        
        await message.answer(welcome_text, reply_markup=get_main_menu_keyboard())
    
    async def start_project_order(self, message: Message, state: FSMContext):
        """Start the project order flow."""
        await state.set_state(ProjectOrderStates.waiting_for_class)
        
        await message.answer(
            "Шаг 1 из 9\n\n"
            "В каком вы классе?",
            reply_markup=get_class_selection_keyboard()
        )
    
    async def process_class(self, message: Message, state: FSMContext):
        """Process class selection."""
        if message.text not in ["9 класс", "10 класс", "11 класс", "Другой класс"]:
            await message.answer("Пожалуйста, выберите класс из предложенных вариантов.")
            return
        
        await state.update_data(class_level=message.text)
        await state.set_state(ProjectOrderStates.waiting_for_subject)
        
        await message.answer(
            "Шаг 2 из 9\n\n"
            "Какой предмет?",
            reply_markup=get_subject_selection_keyboard()
        )
    
    async def process_subject(self, message: Message, state: FSMContext):
        """Process subject selection."""
        await state.update_data(subject=message.text)
        await state.set_state(ProjectOrderStates.waiting_for_work_type)
        
        await message.answer(
            "Шаг 3 из 9\n\n"
            "Какой тип работы вам нужен?",
            reply_markup=get_work_type_keyboard()
        )
    
    async def process_work_type(self, message: Message, state: FSMContext):
        """Process work type selection."""
        work_types = {
            "Проект/исследование": "project",
            "Доклад/реферат": "report",
            "Презентация": "presentation",
            "Комплекс: проект + презентация": "complex"
        }
        
        if message.text not in work_types:
            await message.answer("Пожалуйста, выберите тип работы из предложенных вариантов.")
            return
        
        await state.update_data(work_type=work_types[message.text])
        await state.set_state(ProjectOrderStates.waiting_for_topic)
        
        await message.answer(
            "Шаг 4 из 9\n\n"
            "Какая тема работы? Напишите её или укажите, что темы нет.",
            reply_markup=get_cancel_keyboard()
        )
    
    async def process_topic(self, message: Message, state: FSMContext):
        """Process topic input."""
        await state.update_data(topic=message.text)
        await state.set_state(ProjectOrderStates.waiting_for_requirements)
        
        await message.answer(
            "Шаг 5 из 9\n\n"
            "Напишите требования к работе. "
            "Можете прикрепить файл/фото методички, если есть.",
            reply_markup=get_cancel_keyboard()
        )
    
    async def process_requirements(self, message: Message, state: FSMContext):
        """Process requirements input."""
        requirements = message.text if message.text else "Нет особых требований"
        await state.update_data(requirements=requirements)
        await state.set_state(ProjectOrderStates.waiting_for_volume)
        
        await message.answer(
            "Шаг 6 из 9\n\n"
            "Какой объем работы нужен?",
            reply_markup=get_volume_selection_keyboard()
        )
    
    async def process_volume(self, message: Message, state: FSMContext):
        """Process volume selection."""
        volume_mapping = {
            "до 5 страниц": 5,
            "5–10 страниц": 8,
            "10–15 страниц": 12,
            "15–20 страниц": 18,
            ">20 страниц": 25
        }
        
        if message.text not in volume_mapping:
            await message.answer("Пожалуйста, выберите объем из предложенных вариантов.")
            return
        
        await state.update_data(volume=volume_mapping[message.text])
        await state.set_state(ProjectOrderStates.waiting_for_deadline)
        
        await message.answer(
            "Шаг 7 из 9\n\n"
            "Когда нужна работа? Выберите срок или укажите дату.",
            reply_markup=get_deadline_selection_keyboard()
        )
    
    async def process_deadline(self, message: Message, state: FSMContext):
        """Process deadline selection."""
        deadline_mapping = {
            "3 дня": 3,
            "неделя": 7,
            "2 недели": 14
        }
        
        if message.text in deadline_mapping:
            days = deadline_mapping[message.text]
        elif message.text == "Другой срок":
            await message.answer(
                "Укажите количество дней до дедлайна числом.",
                reply_markup=get_cancel_keyboard()
            )
            return
        else:
            try:
                days = int(message.text)
                if days <= 0:
                    raise ValueError("Days must be positive")
            except ValueError:
                await message.answer("Пожалуйста, укажите количество дней числом.")
                return
        
        await state.update_data(deadline_days=days)
        await state.set_state(ProjectOrderStates.waiting_for_urgency)
        
        await message.answer(
            "Шаг 8 из 9\n\n"
            "Насколько срочный заказ?",
            reply_markup=get_urgency_selection_keyboard()
        )
    
    async def process_urgency(self, message: Message, state: FSMContext):
        """Process urgency selection."""
        if message.text not in ["Обычный", "Срочный (+доплата)"]:
            await message.answer("Пожалуйста, выберите уровень срочности.")
            return
        
        is_urgent = message.text == "Срочный (+доплата)"
        await state.update_data(is_urgent=is_urgent)
        await state.set_state(ProjectOrderStates.waiting_for_contacts)
        
        await message.answer(
            "Шаг 9 из 9\n\n"
            "Напишите, как с вами связаться: имя, ник, email (все в одном сообщении).",
            reply_markup=get_cancel_keyboard()
        )
    
    async def process_contacts(self, message: Message, state: FSMContext):
        """Process contact information."""
        await state.update_data(contacts=message.text)
        
        # Get all collected data
        data = await state.get_data()
        
        # Calculate tariffs with different pricing tiers
        tariffs = self.calculate_tariffs(data)
        
        # Show tariffs to user
        await state.set_state(ProjectOrderStates.showing_tariffs)
        
        tariff_info = (
            f"Ваш заказ:\n"
            f"• Класс: {data['class_level']}\n"
            f"• Предмет: {data['subject']}\n"
            f"• Тип: {data['work_type']}\n"
            f"• Тема: {data['topic']}\n"
            f"• Объем: ~{data['volume']} стр.\n"
            f"• Срок: {data['deadline_days']} дней\n"
            f"• Срочность: {'Срочный' if data['is_urgent'] else 'Обычный'}\n\n"
            
            f"Доступные тарифы:\n"
        )
        
        for tariff_name, tariff_data in tariffs.items():
            tariff_info += (
                f"\n<b>{tariff_data['name']}</b> - {tariff_data['price']} ₽\n"
                f"• {tariff_data['description']}\n"
                f"• Срок: {tariff_data['delivery_time']} дней\n"
            )
        
        await message.answer(
            tariff_info,
            reply_markup=get_tariff_selection_keyboard(tariffs),
            parse_mode="HTML"
        )
    
    def calculate_tariffs(self, data: Dict[str, Any]) -> Dict[str, Dict[str, Any]]:
        """Calculate different tariff options based on collected data."""
        volume = data['volume']
        deadline_days = data['deadline_days']
        is_urgent = data['is_urgent']
        work_type = data['work_type']
        
        # Determine subject complexity based on subject name (simplified)
        subject_complexity = self._determine_subject_complexity(data['subject'])
        
        # Determine if presentation is needed based on work type
        need_presentation = work_type in ['presentation', 'complex']
        slides_count = 10 if need_presentation else 0  # Default to 10 slides if needed
        
        tariffs = {}
        
        # Draft tariff
        draft_price = PricingService.calculate_price(
            volume=volume,
            tariff='draft',
            subject_complexity=subject_complexity,
            deadline_days=deadline_days,
            need_presentation=need_presentation,
            slides_count=slides_count,
            need_consultation=False,
            extra_hours=0.0
        )
        
        tariffs['draft'] = {
            'name': 'Черновик',
            'description': 'Базовая версия с минимальной редактурой',
            'price': draft_price['final_price'],
            'delivery_time': deadline_days + 2 if is_urgent else deadline_days,
            'details': draft_price
        }
        
        # Standard tariff
        standard_price = PricingService.calculate_price(
            volume=volume,
            tariff='standard',
            subject_complexity=subject_complexity,
            deadline_days=deadline_days,
            need_presentation=need_presentation,
            slides_count=slides_count,
            need_consultation=False,
            extra_hours=0.0
        )
        
        tariffs['standard'] = {
            'name': 'Стандарт',
            'description': 'Качественная работа с полной редактурой',
            'price': standard_price['final_price'],
            'delivery_time': deadline_days + 1 if is_urgent else deadline_days,
            'details': standard_price
        }
        
        # Premium tariff
        premium_price = PricingService.calculate_price(
            volume=volume,
            tariff='premium',
            subject_complexity=subject_complexity,
            deadline_days=deadline_days,
            need_presentation=need_presentation,
            slides_count=slides_count,
            need_consultation=True,  # Include consultation in premium
            extra_hours=1.0  # Include 1 hour of revisions in premium
        )
        
        tariffs['premium'] = {
            'name': 'Премиум',
            'description': 'Премиум-качество с консультацией и доработками',
            'price': premium_price['final_price'],
            'delivery_time': deadline_days,  # No extra time for urgent orders in premium
            'details': premium_price
        }
        
        return tariffs
    
    def _determine_subject_complexity(self, subject: str) -> str:
        """Determine subject complexity based on subject name."""
        easy_subjects = [
            'Русский язык', 'Литература', 'История', 'Обществознание', 
            'География', 'Другой предмет'
        ]
        medium_subjects = [
            'Математика', 'Английский язык', 'Биология'
        ]
        hard_subjects = [
            'Физика', 'Химия', 'Информатика'
        ]
        
        if subject in easy_subjects:
            return 'easy'
        elif subject in hard_subjects:
            return 'hard'
        else:
            return 'medium'
    
    async def process_tariff_selection(self, callback_query: CallbackQuery, state: FSMContext):
        """Process tariff selection from inline keyboard."""
        await callback_query.answer()  # Remove loading indicator
        
        selected_tariff = callback_query.data.split('_')[1]
        data = await state.get_data()
        
        # Update state with selected tariff
        await state.update_data(selected_tariff=selected_tariff)
        await state.set_state(ProjectOrderStates.confirming_order)
        
        # Get tariff details
        tariffs = self.calculate_tariffs(data)
        selected_tariff_info = tariffs[selected_tariff]
        
        confirmation_text = (
            f"Вы выбрали тариф: <b>{selected_tariff_info['name']}</b>\n"
            f"Цена: <b>{selected_tariff_info['price']} ₽</b>\n"
            f"Срок выполнения: <b>{selected_tariff_info['delivery_time']} дней</b>\n\n"
            
            f"Детали заказа:\n"
            f"• Класс: {data['class_level']}\n"
            f"• Предмет: {data['subject']}\n"
            f"• Тип: {data['work_type']}\n"
            f"• Тема: {data['topic']}\n"
            f"• Объем: ~{data['volume']} стр.\n"
            f"• Срочность: {'Срочный' if data['is_urgent'] else 'Обычный'}\n\n"
            
            f"Подтвердите заказ или отмените его."
        )
        
        # Create confirmation keyboard (simplified)
        from aiogram.utils.keyboard import InlineKeyboardBuilder
        builder = InlineKeyboardBuilder()
        builder.add(
            InlineKeyboardButton(text="✅ Подтвердить заказ", callback_data="confirm_order"),
            InlineKeyboardButton(text="❌ Отменить", callback_data="cancel_order")
        )
        
        await callback_query.message.edit_text(
            confirmation_text,
            reply_markup=builder.as_markup(),
            parse_mode="HTML"
        )
    
    async def confirm_order(self, callback_query: CallbackQuery, state: FSMContext):
        """Process order confirmation."""
        await callback_query.answer()
        
        # Get all order data
        data = await state.get_data()
        
        # Send order to n8n webhook
        order_data = {
            'user_id': callback_query.from_user.id,
            'username': callback_query.from_user.username,
            'full_name': callback_query.from_user.full_name,
            'class_level': data['class_level'],
            'subject': data['subject'],
            'work_type': data['work_type'],
            'topic': data['topic'],
            'requirements': data['requirements'],
            'volume': data['volume'],
            'deadline_days': data['deadline_days'],
            'is_urgent': data['is_urgent'],
            'contacts': data['contacts'],
            'selected_tariff': data['selected_tariff'],
            'order_status': 'new',
            'payment_status': 'pending'
        }
        
        # Send to n8n webhook (implementation would go here)
        await self.send_to_n8n_webhook(order_data)
        
        # Reset state and show success message
        await state.clear()
        
        success_text = (
            "✅ Заказ успешно оформлен!\n\n"
            f"Номер заказа: <b>{callback_query.from_user.id}{len(str(callback_query.from_user.id))}</b>\n"
            f"Тариф: <b>{data['selected_tariff'].title()}</b>\n"
            f"Цена: <b>{self.calculate_tariffs(data)[data['selected_tariff']]['price']} ₽</b>\n\n"
            
            "Скоро с вами свяжутся для подтверждения оплаты.\n"
            "Вы можете проверить статус заказа командой /status"
        )
        
        await callback_query.message.edit_text(success_text, parse_mode="HTML")
    
    async def send_to_n8n_webhook(self, order_data: Dict[str, Any]):
        """Send order data to n8n webhook."""
        success = await self.n8n_service.send_order_data(order_data)
        if success:
            logger.info(f"Order {order_data['user_id']} sent to n8n successfully")
        else:
            logger.error(f"Failed to send order {order_data['user_id']} to n8n")
    
    async def handle_notes_order(self, message: Message, state: FSMContext):
        """Handle notes order request."""
        await message.answer("Функция заказа конспектов в разработке.")
    
    async def handle_presentation_order(self, message: Message, state: FSMContext):
        """Handle presentation order request."""
        await message.answer("Функция заказа презентаций в разработке.")
    
    async def handle_essay_order(self, message: Message, state: FSMContext):
        """Handle essay order request."""
        await message.answer("Функция заказа эссе в разработке.")
    
    async def handle_resume_order(self, message: Message, state: FSMContext):
        """Handle resume order request."""
        await message.answer("Функция заказа резюме в разработке.")
    
    async def how_it_works(self, message: Message, state: FSMContext):
        """Show how it works information."""
        await message.answer(
            "Как это работает:\n\n"
            "1. Вы выбираете тип работы\n"
            "2. Заполняете все необходимые данные\n"
            "3. Получаете расчет стоимости и выбираете тариф\n"
            "4. Оплачиваете заказ\n"
            "5. Мы создаем работу с помощью ИИ и ручной доработки\n"
            "6. Отправляем готовую работу вам в бот\n\n"
            "Все просто и удобно!"
        )
    
    async def support_request(self, message: Message, state: FSMContext):
        """Handle support request."""
        await message.answer("Отправьте ваш вопрос, и мы ответим вам в ближайшее время.")
    
    async def check_status(self, message: Message, state: FSMContext):
        """Handle status check request."""
        await message.answer("Для проверки статуса заказа введите команду /status с номером заказа.")
    
    async def run(self):
        """Run the bot."""
        logger.info("Starting bot...")
        await self.dp.start_polling(self.bot)


# For testing purposes
if __name__ == "__main__":
    if not settings.TELEGRAM_BOT_TOKEN:
        print("Error: TELEGRAM_BOT_TOKEN is not set in environment variables")
    else:
        bot_instance = SchoolAssignmentBot()
        asyncio.run(bot_instance.run())