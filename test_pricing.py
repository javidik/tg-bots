"""
Test script for the pricing service.
Demonstrates how the pricing calculation works with different parameters.
"""

from services.pricing_service import PricingService


def test_pricing_calculations():
    """Test various pricing scenarios."""
    print("=== Testing Pricing Calculations ===\n")
    
    # Test case 1: Standard order
    print("Test 1: Standard 12-page project, medium subject, 5 days")
    result1 = PricingService.calculate_price(
        volume=12,
        tariff='standard',
        subject_complexity='medium',
        deadline_days=5,
        need_presentation=False,
        slides_count=0,
        need_consultation=False,
        extra_hours=0.0
    )
    print(f"Final price: {result1['final_price']} ₽\n")
    
    # Test case 2: Premium order with presentation
    print("Test 2: Premium 15-page project with presentation, hard subject, 3 days")
    result2 = PricingService.calculate_price(
        volume=15,
        tariff='premium',
        subject_complexity='hard',
        deadline_days=3,
        need_presentation=True,
        slides_count=12,
        need_consultation=True,
        extra_hours=1.5
    )
    print(f"Final price: {result2['final_price']} ₽\n")
    
    # Test case 3: Draft order, large volume
    print("Test 3: Draft 25-page project, easy subject, 14 days")
    result3 = PricingService.calculate_price(
        volume=25,
        tariff='draft',
        subject_complexity='easy',
        deadline_days=14,
        need_presentation=False,
        slides_count=0,
        need_consultation=False,
        extra_hours=0.0
    )
    print(f"Final price: {result3['final_price']} ₽\n")
    
    # Detailed breakdown for test case 2
    print("Detailed breakdown for Test 2:")
    for key, value in result2.items():
        print(f"  {key}: {value}")
    print()


def test_tariff_calculations():
    """Test tariff-specific calculations similar to what the bot would do."""
    print("=== Testing Tariff Calculations (Bot-style) ===\n")
    
    # Simulate order data from the bot
    order_data = {
        'volume': 10,
        'deadline_days': 7,
        'is_urgent': False,
        'work_type': 'project',
        'subject': 'Математика'  # This would be mapped to 'medium' complexity
    }
    
    # Calculate different tariffs
    tariffs = {}
    
    # Draft tariff
    draft_price = PricingService.calculate_price(
        volume=order_data['volume'],
        tariff='draft',
        subject_complexity='medium',  # Based on subject mapping
        deadline_days=order_data['deadline_days'],
        need_presentation=order_data['work_type'] in ['presentation', 'complex'],
        slides_count=10 if order_data['work_type'] in ['presentation', 'complex'] else 0,
        need_consultation=False,
        extra_hours=0.0
    )
    
    tariffs['draft'] = {
        'name': 'Черновик',
        'description': 'Базовая версия с минимальной редактурой',
        'price': draft_price['final_price'],
        'delivery_time': order_data['deadline_days'] + 2 if order_data['is_urgent'] else order_data['deadline_days'],
        'details': draft_price
    }
    
    # Standard tariff
    standard_price = PricingService.calculate_price(
        volume=order_data['volume'],
        tariff='standard',
        subject_complexity='medium',
        deadline_days=order_data['deadline_days'],
        need_presentation=order_data['work_type'] in ['presentation', 'complex'],
        slides_count=10 if order_data['work_type'] in ['presentation', 'complex'] else 0,
        need_consultation=False,
        extra_hours=0.0
    )
    
    tariffs['standard'] = {
        'name': 'Стандарт',
        'description': 'Качественная работа с полной редактурой',
        'price': standard_price['final_price'],
        'delivery_time': order_data['deadline_days'] + 1 if order_data['is_urgent'] else order_data['deadline_days'],
        'details': standard_price
    }
    
    # Premium tariff
    premium_price = PricingService.calculate_price(
        volume=order_data['volume'],
        tariff='premium',
        subject_complexity='medium',
        deadline_days=order_data['deadline_days'],
        need_presentation=order_data['work_type'] in ['presentation', 'complex'],
        slides_count=10 if order_data['work_type'] in ['presentation', 'complex'] else 0,
        need_consultation=True,  # Include consultation in premium
        extra_hours=1.0  # Include 1 hour of revisions in premium
    )
    
    tariffs['premium'] = {
        'name': 'Премиум',
        'description': 'Премиум-качество с консультацией и доработками',
        'price': premium_price['final_price'],
        'delivery_time': order_data['deadline_days'],  # No extra time for urgent orders in premium
        'details': premium_price
    }
    
    # Print tariff options
    for tariff_name, tariff_info in tariffs.items():
        print(f"{tariff_info['name']} - {tariff_info['price']} ₽")
        print(f"  {tariff_info['description']}")
        print(f"  Срок: {tariff_info['delivery_time']} дней")
        print()
    
    print("Detailed pricing breakdown for Premium:")
    for key, value in premium_price.items():
        print(f"  {key}: {value}")
    print()


if __name__ == "__main__":
    test_pricing_calculations()
    test_tariff_calculations()