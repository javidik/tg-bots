"""
Service module for Perplexity API integration.
Handles generating content for school assignments using Perplexity AI.
"""

import aiohttp
import logging
from typing import Dict, Any, Optional

from config.settings import settings


logger = logging.getLogger(__name__)


class PerplexityService:
    """Service class for Perplexity API integration."""
    
    def __init__(self):
        """Initialize the Perplexity service with API key."""
        self.api_key = settings.PERPLEXITY_API_KEY
        self.base_url = "https://api.perplexity.ai/chat/completions"
    
    async def generate_content(self, prompt: str, model: str = "llama-3.1-sonar-small-128k-online") -> Optional[str]:
        """
        Generate content using Perplexity API.
        
        Args:
            prompt: The prompt to send to the API
            model: The model to use (default is a suitable one for content creation)
            
        Returns:
            Generated content as string or None if failed
        """
        if not self.api_key:
            logger.error("PERPLEXITY_API_KEY is not configured")
            return None
        
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        
        payload = {
            "model": model,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "temperature": 0.7,
            "max_tokens": 4096
        }
        
        try:
            async with aiohttp.ClientSession() as session:
                async with session.post(
                    self.base_url,
                    headers=headers,
                    json=payload
                ) as response:
                    if response.status == 200:
                        data = await response.json()
                        content = data['choices'][0]['message']['content']
                        logger.info("Content generated successfully with Perplexity API")
                        return content
                    else:
                        error_text = await response.text()
                        logger.error(f"Perplexity API error {response.status}: {error_text}")
                        return None
        except aiohttp.ClientError as e:
            logger.error(f"Client error when calling Perplexity API: {e}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error when calling Perplexity API: {e}")
            return None
    
    async def generate_project_content(self, data: Dict[str, Any]) -> Optional[str]:
        """
        Generate content for a school project.
        
        Args:
            data: Dictionary containing project information
            
        Returns:
            Generated project content or None if failed
        """
        from services.prompt_service import PromptService
        
        prompt = PromptService.get_project_prompt(data)
        return await self.generate_content(prompt)
    
    async def generate_presentation_content(self, data: Dict[str, Any]) -> Optional[str]:
        """
        Generate content for a presentation.
        
        Args:
            data: Dictionary containing presentation information
            
        Returns:
            Generated presentation content or None if failed
        """
        from services.prompt_service import PromptService
        
        prompt = PromptService.get_presentation_prompt(data)
        return await self.generate_content(prompt)
    
    async def generate_notes_content(self, data: Dict[str, Any]) -> Optional[str]:
        """
        Generate content for study notes.
        
        Args:
            data: Dictionary containing notes information
            
        Returns:
            Generated notes content or None if failed
        """
        from services.prompt_service import PromptService
        
        prompt = PromptService.get_notes_prompt(data)
        return await self.generate_content(prompt)
    
    async def generate_essay_content(self, data: Dict[str, Any]) -> Optional[str]:
        """
        Generate content for an essay.
        
        Args:
            data: Dictionary containing essay information
            
        Returns:
            Generated essay content or None if failed
        """
        from services.prompt_service import PromptService
        
        prompt = PromptService.get_essay_prompt(data)
        return await self.generate_content(prompt)
    
    async def generate_resume_content(self, data: Dict[str, Any]) -> Optional[str]:
        """
        Generate content for a resume or cover letter.
        
        Args:
            data: Dictionary containing resume information
            
        Returns:
            Generated resume content or None if failed
        """
        from services.prompt_service import PromptService
        
        prompt = PromptService.get_resume_prompt(data)
        return await self.generate_content(prompt)


# Example usage
if __name__ == "__main__":
    import asyncio
    
    async def test_perplexity_service():
        service = PerplexityService()
        
        test_data = {
            'topic': 'Исследование свойств квадратичных функций',
            'class_level': '9 класс',
            'subject': 'Алгебра',
            'work_type': 'project',
            'volume': 10,
            'requirements': 'Объем 10 страниц, с графиками и примерами'
        }
        
        content = await service.generate_project_content(test_data)
        if content:
            print("Generated content:")
            print(content[:500], "...")  # Print first 500 chars
        else:
            print("Failed to generate content")
    
    # Only run if settings are properly configured
    if settings.PERPLEXITY_API_KEY:
        asyncio.run(test_perplexity_service())
    else:
        print("PERPLEXITY_API_KEY not set, skipping test")