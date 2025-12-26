"""
Service module for handling pricing calculations for school assignment orders.
Implements the pricing formulas as specified in the project requirements.
"""

import math
from typing import Dict, Optional


class PricingService:
    """
    Service class to calculate prices for school assignments based on various parameters.
    """
    
    # Base constants
    BASE_RATE_PER_PAGE = 100  # S_base: базовая ставка за страницу для Стандарта
    SLIDE_RATE = 85  # S_sl: цена за слайд (в диапазоне 70-100)
    CONSULTATION_FIX = 500  # P_consult_fix: фикс за консультацию
    HOURLY_RATE = 600  # S_hour: часовая ставка за доработки
    PAYMENT_COMMISSION = 0.05  # C_proc: комиссия платёжной системы (5%)
    
    # Coefficients for tariffs
    TARIFF_COEFFICIENTS = {
        'draft': 0.6,      # Черновик
        'standard': 1.0,   # Стандарт
        'premium': 1.8     # Премиум
    }
    
    # Coefficients for subjects
    SUBJECT_COEFFICIENTS = {
        'easy': 1.0,
        'medium': 1.1,
        'hard': 1.25
    }
    
    @classmethod
    def calculate_price(
        cls,
        volume: int,  # V: объём текста (страниц)
        tariff: str,  # Тариф: draft, standard, premium
        subject_complexity: str = 'medium',  # Сложность предмета: easy, medium, hard
        deadline_days: int = 7,  # D: количество дней до дедлайна
        need_presentation: bool = False,  # Нужна ли презентация?
        slides_count: int = 0,  # N_sl: количество слайдов
        need_consultation: bool = False,  # Нужна ли консультация?
        extra_hours: float = 0.0  # T: время дополнительной доработки (часы)
    ) -> Dict[str, float]:
        """
        Calculate the final price based on the specified formula.
        
        Args:
            volume: Number of pages
            tariff: Type of tariff ('draft', 'standard', 'premium')
            subject_complexity: Complexity of the subject ('easy', 'medium', 'hard')
            deadline_days: Days until deadline
            need_presentation: Whether a presentation is needed
            slides_count: Number of slides if presentation needed
            need_consultation: Whether consultation is needed
            extra_hours: Extra hours for revisions
        
        Returns:
            Dictionary with detailed price breakdown
        """
        
        # 1) Базовая цена текста: Price_text_base = V * S_base * k_tar * k_subj
        base_text_price = (
            volume * 
            cls.BASE_RATE_PER_PAGE * 
            cls.TARIFF_COEFFICIENTS.get(tariff, cls.TARIFF_COEFFICIENTS['standard']) * 
            cls.SUBJECT_COEFFICIENTS.get(subject_complexity, cls.SUBJECT_COEFFICIENTS['medium'])
        )
        
        # 2) Учёт объёма: k_size
        size_coefficient = cls._calculate_size_coefficient(volume)
        text_price_with_size = base_text_price * size_coefficient
        
        # 3) Учёт срочности: k_rush
        rush_coefficient = cls._calculate_rush_coefficient(deadline_days)
        text_price_with_rush = text_price_with_size * rush_coefficient
        
        # 4) Презентация: P_ppt
        presentation_price = cls._calculate_presentation_price(need_presentation, slides_count)
        
        # 5) Консультация: P_consult
        consultation_price = cls._calculate_consultation_price(need_consultation)
        
        # 6) Доработки: P_extra
        extra_work_price = cls._calculate_extra_work_price(extra_hours)
        
        # 7) Цена без учёта комиссии: Price_raw
        raw_price = (
            text_price_with_rush + 
            presentation_price + 
            consultation_price + 
            extra_work_price
        )
        
        # 8) Финальная цена для клиента с учётом комиссии: Price_final
        final_price = cls._calculate_final_price_with_commission(raw_price)
        
        return {
            'base_text_price': round(base_text_price, 2),
            'size_coefficient': size_coefficient,
            'text_price_with_size': round(text_price_with_size, 2),
            'rush_coefficient': rush_coefficient,
            'text_price_with_rush': round(text_price_with_rush, 2),
            'presentation_price': round(presentation_price, 2),
            'consultation_price': round(consultation_price, 2),
            'extra_work_price': round(extra_work_price, 2),
            'raw_price': round(raw_price, 2),
            'commission_rate': cls.PAYMENT_COMMISSION,
            'final_price': final_price
        }
    
    @classmethod
    def _calculate_size_coefficient(cls, volume: int) -> float:
        """
        Calculate size coefficient based on volume:
        - if V <= 10 → 1.0
        - if 10 < V <= 15 → 1.1
        - if 15 < V <= 20 → 1.2
        - if V > 20 → 1.3
        """
        if volume <= 10:
            return 1.0
        elif 10 < volume <= 15:
            return 1.1
        elif 15 < volume <= 20:
            return 1.2
        else:
            return 1.3
    
    @classmethod
    def _calculate_rush_coefficient(cls, deadline_days: int) -> float:
        """
        Calculate rush coefficient based on deadline:
        - if D >= 7 → 1.0
        - if 3 <= D < 7 → 1.3
        - if D < 3 → 1.7
        """
        if deadline_days >= 7:
            return 1.0
        elif 3 <= deadline_days < 7:
            return 1.3
        else:
            return 1.7
    
    @classmethod
    def _calculate_presentation_price(cls, need_presentation: bool, slides_count: int) -> float:
        """
        Calculate presentation price: N_sl * S_sl if needed, otherwise 0
        """
        if need_presentation:
            return slides_count * cls.SLIDE_RATE
        return 0.0
    
    @classmethod
    def _calculate_consultation_price(cls, need_consultation: bool) -> float:
        """
        Calculate consultation price: P_consult_fix if needed, otherwise 0
        """
        if need_consultation:
            return cls.CONSULTATION_FIX
        return 0.0
    
    @classmethod
    def _calculate_extra_work_price(cls, extra_hours: float) -> float:
        """
        Calculate extra work price: T * S_hour
        """
        return extra_hours * cls.HOURLY_RATE
    
    @classmethod
    def _calculate_final_price_with_commission(cls, raw_price: float) -> int:
        """
        Calculate final price accounting for payment commission: 
        round up(raw_price / (1 - C_proc))
        """
        price_with_commission = raw_price / (1 - cls.PAYMENT_COMMISSION)
        return math.ceil(price_with_commission)


# Example usage and testing
if __name__ == "__main__":
    # Test the pricing calculation
    result = PricingService.calculate_price(
        volume=12,
        tariff='standard',
        subject_complexity='medium',
        deadline_days=5,
        need_presentation=True,
        slides_count=10,
        need_consultation=False,
        extra_hours=2.0
    )
    
    print("Price calculation result:")
    for key, value in result.items():
        print(f"  {key}: {value}")
    
    print(f"\nFinal price: {result['final_price']} ₽")