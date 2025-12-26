"""
Service module for n8n integration.
Handles sending data to n8n webhooks and processing responses.
"""

import aiohttp
import logging
from typing import Dict, Any, Optional

from config.settings import settings


logger = logging.getLogger(__name__)


class N8nService:
    """Service class for n8n integration."""
    
    def __init__(self):
        """Initialize the n8n service with the webhook URL."""
        self.webhook_url = settings.N8N_WEBHOOK_URL
    
    async def send_order_data(self, order_data: Dict[str, Any]) -> bool:
        """
        Send order data to n8n webhook.
        
        Args:
            order_data: Dictionary containing order information
            
        Returns:
            True if successful, False otherwise
        """
        if not self.webhook_url:
            logger.error("N8N_WEBHOOK_URL is not configured")
            return False
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.webhook_url,
                    json=order_data,
                    headers={'Content-Type': 'application/json'}
                ) as response:
                    if response.status == 200:
                        logger.info(f"Order {order_data.get('user_id')} sent to n8n successfully")
                        return True
                    else:
                        logger.error(f"Failed to send order to n8n: {response.status}, {await response.text()}")
                        return False
        except aiohttp.ClientError as e:
            logger.error(f"Client error when sending order to n8n: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error when sending order to n8n: {e}")
            return False
    
    async def update_order_status(self, order_id: str, new_status: str) -> bool:
        """
        Update order status in the system via n8n webhook.
        
        Args:
            order_id: Unique identifier of the order
            new_status: New status to set
            
        Returns:
            True if successful, False otherwise
        """
        if not self.webhook_url:
            logger.error("N8N_WEBHOOK_URL is not configured")
            return False
        
        status_update_data = {
            'order_id': order_id,
            'new_status': new_status,
            'action': 'update_status'
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.webhook_url,
                    json=status_update_data,
                    headers={'Content-Type': 'application/json'}
                ) as response:
                    if response.status == 200:
                        logger.info(f"Status for order {order_id} updated to {new_status}")
                        return True
                    else:
                        logger.error(f"Failed to update order status: {response.status}, {await response.text()}")
                        return False
        except Exception as e:
            logger.error(f"Error updating order status: {e}")
            return False
    
    async def get_order_status(self, order_id: str) -> Optional[Dict[str, Any]]:
        """
        Get current order status from the system.
        
        Args:
            order_id: Unique identifier of the order
            
        Returns:
            Dictionary with order status information or None if failed
        """
        # This would typically be implemented with a GET request to a specific endpoint
        # For now, we'll simulate this with a webhook that handles status queries
        if not self.webhook_url:
            logger.error("N8N_WEBHOOK_URL is not configured")
            return None
        
        status_query_data = {
            'order_id': order_id,
            'action': 'get_status'
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.webhook_url,
                    json=status_query_data,
                    headers={'Content-Type': 'application/json'}
                ) as response:
                    if response.status == 200:
                        return await response.json()
                    else:
                        logger.error(f"Failed to get order status: {response.status}, {await response.text()}")
                        return None
        except Exception as e:
            logger.error(f"Error getting order status: {e}")
            return None


# Example usage
if __name__ == "__main__":
    import asyncio
    
    async def test_n8n_service():
        service = N8nService()
        
        test_order = {
            'user_id': 123456789,
            'username': 'test_user',
            'full_name': 'Test User',
            'class_level': '10 класс',
            'subject': 'Математика',
            'work_type': 'project',
            'topic': 'Исследование свойств квадратичных функций',
            'requirements': 'Объем 10 страниц, с графиками и примерами',
            'volume': 10,
            'deadline_days': 7,
            'is_urgent': False,
            'contacts': 'Test User, @test_user, test@example.com',
            'selected_tariff': 'standard',
            'order_status': 'new',
            'payment_status': 'pending'
        }
        
        success = await service.send_order_data(test_order)
        print(f"Order sent successfully: {success}")
    
    # Only run if settings are properly configured
    if settings.N8N_WEBHOOK_URL:
        asyncio.run(test_n8n_service())
    else:
        print("N8N_WEBHOOK_URL not set, skipping test")