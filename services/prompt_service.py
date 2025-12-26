"""
Service module for handling AI prompt templates for different types of school assignments.
"""

from typing import Dict, Any


class PromptService:
    """Service class for managing AI prompts for different assignment types."""
    
    @staticmethod
    def get_project_prompt(data: Dict[str, Any]) -> str:
        """
        Generate a prompt for a school project/research assignment.
        
        Args:
            data: Dictionary containing order information
            
        Returns:
            Formatted prompt string
        """
        prompt = f"""
        Создай подробный школьный проект или исследование по теме "{data['topic']}" 
        для ученика {data['class_level']} класса по предмету "{data['subject']}".
        
        Требования:
        - Объем: ~{data['volume']} страниц
        - Уровень сложности: {data.get('subject_complexity', 'средний')}
        - Тип работы: {data['work_type']}
        - Дополнительные требования: {data['requirements']}
        
        Структура проекта должна включать:
        1. Введение (актуальность темы, цели и задачи исследования)
        2. Основная часть (теоретическая и практическая)
        3. Заключение (выводы по проделанной работе)
        4. Список использованных источников
        
        Сделай проект познавательным, интересным и соответствующим возрасту ученика.
        Используй доступный язык изложения, добавь примеры и иллюстрации где это уместно.
        """
        
        return prompt.strip()
    
    @staticmethod
    def get_presentation_prompt(data: Dict[str, Any]) -> str:
        """
        Generate a prompt for a presentation.
        
        Args:
            data: Dictionary containing order information
            
        Returns:
            Formatted prompt string
        """
        slides_count = data.get('slides_count', 10)
        
        prompt = f"""
        Создай структуру презентации по теме "{data['topic']}" 
        для ученика {data['class_level']} класса по предмету "{data['subject']}".
        
        Требования:
        - Количество слайдов: {slides_count}
        - Уровень сложности: {data.get('subject_complexity', 'средний')}
        - Тип презентации: {data['work_type']}
        - Дополнительные требования: {data['requirements']}
        
        Структура презентации:
        1. Титульный слайд
        2. Слайд с целями и задачами
        3. Основные разделы по теме (с ключевыми моментами)
        4. Выводы
        5. Список источников
        
        Для каждого слайда укажи:
        - заголовок
        - основные тезисы
        - возможные иллюстрации или графики
        
        Сделай презентацию информативной, визуально привлекательной и подходящей для школьного уровня.
        """
        
        return prompt.strip()
    
    @staticmethod
    def get_notes_prompt(data: Dict[str, Any]) -> str:
        """
        Generate a prompt for study notes.
        
        Args:
            data: Dictionary containing order information
            
        Returns:
            Formatted prompt string
        """
        format_type = data.get('notes_format', 'подробный')
        
        prompt = f"""
        Создай учебные конспекты по теме "{data['topic']}" 
        для ученика {data['class_level']} класса по предмету "{data['subject']}".
        
        Требования:
        - Формат: {format_type}
        - Уровень сложности: {data.get('subject_complexity', 'средний')}
        - Дополнительные требования: {data['requirements']}
        
        Конспект должен содержать:
        - основные понятия и определения
        - ключевые факты и идеи
        - примеры и иллюстрации (если применимо)
        - схемы, таблицы или диаграммы (если применимо)
        
        Сделай конспект структурированным, понятным и удобным для повторения.
        """
        
        return prompt.strip()
    
    @staticmethod
    def get_essay_prompt(data: Dict[str, Any]) -> str:
        """
        Generate a prompt for an essay.
        
        Args:
            data: Dictionary containing order information
            
        Returns:
            Formatted prompt string
        """
        prompt = f"""
        Напиши эссе по теме "{data['topic']}" 
        для ученика {data['class_level']} класса по предмету "{data['subject']}".
        
        Требования:
        - Объем: ~{data['volume']} страниц
        - Уровень сложности: {data.get('subject_complexity', 'средний')}
        - Дополнительные требования: {data['requirements']}
        
        Структура эссе:
        1. Введение (постановка проблемы/темы)
        2. Основная часть (аргументы, примеры, рассуждения)
        3. Заключение (выводы, личное мнение)
        
        Сделай эссе аргументированным, логичным и отражающим личную точку зрения ученика.
        """
        
        return prompt.strip()
    
    @staticmethod
    def get_resume_prompt(data: Dict[str, Any]) -> str:
        """
        Generate a prompt for a resume or cover letter.
        
        Args:
            data: Dictionary containing order information
            
        Returns:
            Formatted prompt string
        """
        resume_type = data.get('resume_type', 'резюме')
        
        prompt = f"""
        Создай {resume_type} для ученика {data['class_level']} класса.
        
        Информация:
        - Достижения: {data.get('achievements', 'не указаны')}
        - Интересы: {data.get('interests', 'не указаны')}
        - Куда поступает: {data.get('destination', 'не указано')}
        - Дополнительные требования: {data['requirements']}
        
        Для резюме включи:
        - Контактную информацию
        - Объектив (краткое описание целей)
        - Образование
        - Навыки и компетенции
        - Достижения и опыт (если есть)
        - Интересы и увлечения
        
        Для мотивационного письма включи:
        - Обращение
        - Мотивацию и цели
        - Соответствие требованиям
        - Заключение с выражением заинтересованности
        
        Сделай документ профессионально выглядящим, убедительным и отражающим личность ученика.
        """
        
        return prompt.strip()
    
    @staticmethod
    def get_prompt_for_work_type(work_type: str, data: Dict[str, Any]) -> str:
        """
        Get the appropriate prompt based on work type.
        
        Args:
            work_type: Type of work (project, presentation, notes, essay, resume)
            data: Dictionary containing order information
            
        Returns:
            Formatted prompt string
        """
        prompt_mapping = {
            'project': PromptService.get_project_prompt,
            'report': PromptService.get_project_prompt,  # Reports use same structure as projects
            'presentation': PromptService.get_presentation_prompt,
            'complex': PromptService.get_project_prompt,  # For complex orders, start with project
            'notes': PromptService.get_notes_prompt,
            'essay': PromptService.get_essay_prompt,
            'resume': PromptService.get_resume_prompt
        }
        
        handler = prompt_mapping.get(work_type)
        if handler:
            return handler(data)
        else:
            # Default to project prompt if work type is unknown
            return PromptService.get_project_prompt(data)