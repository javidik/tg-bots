"""
Entry point script to run the school assignment automation bot.
"""

import asyncio
import logging
from bot.main import SchoolAssignmentBot


def main():
    """Main entry point for the bot."""
    # Configure logging
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    
    logger = logging.getLogger(__name__)
    
    logger.info("Starting School Assignment Automation Bot...")
    
    # Create and run the bot
    bot = SchoolAssignmentBot()
    
    try:
        asyncio.run(bot.run())
    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Error running bot: {e}")
        raise


if __name__ == "__main__":
    main()