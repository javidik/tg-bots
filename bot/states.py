"""
FSM states for the school assignment automation bot.
Defines all possible states for the conversation flow.
"""

from aiogram.fsm.state import State, StatesGroup


class ProjectOrderStates(StatesGroup):
    """States for the 'Make a Project' order flow."""
    
    # Initial state - waiting for class selection
    waiting_for_class = State()
    
    # Waiting for subject selection
    waiting_for_subject = State()
    
    # Waiting for work type selection
    waiting_for_work_type = State()
    
    # Waiting for topic input
    waiting_for_topic = State()
    
    # Waiting for requirements input
    waiting_for_requirements = State()
    
    # Waiting for volume selection
    waiting_for_volume = State()
    
    # Waiting for deadline selection
    waiting_for_deadline = State()
    
    # Waiting for urgency selection
    waiting_for_urgency = State()
    
    # Waiting for contact information
    waiting_for_contacts = State()
    
    # Showing calculated tariffs and waiting for selection
    showing_tariffs = State()
    
    # Confirming the order
    confirming_order = State()


class SupportStates(StatesGroup):
    """States for the support conversation flow."""
    
    # Waiting for support question
    waiting_for_question = State()
    
    # Waiting for admin response (when handling support from admin side)
    waiting_for_admin_response = State()


class StatusCheckStates(StatesGroup):
    """States for checking order status."""
    
    # Waiting for order ID
    waiting_for_order_id = State()


class OtherProductStates(StatesGroup):
    """States for other product types (notes, presentations, essays, resumes)."""
    
    # For notes
    waiting_for_notes_subject = State()
    waiting_for_notes_topic = State()
    waiting_for_notes_format = State()
    waiting_for_notes_class = State()
    
    # For presentations
    waiting_for_presentation_topic = State()
    waiting_for_presentation_subject = State()
    waiting_for_presentation_slides_count = State()
    waiting_for_presentation_images = State()
    
    # For essays
    waiting_for_essay_subject = State()
    waiting_for_essay_topic = State()
    waiting_for_essay_volume = State()
    
    # For resumes
    waiting_for_resume_type = State()
    waiting_for_resume_achievements = State()
    waiting_for_resume_interests = State()
    waiting_for_resume_destination = State()