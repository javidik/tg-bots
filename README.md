# School Assignment Automation Bot

This is a Telegram bot that automates the creation of school projects, presentations, essays, and other academic materials using AI integration with Perplexity API and workflow automation with n8n.

## Features
- Interactive bot for ordering school assignments
- Automated pricing calculation
- Integration with n8n for workflow automation
- Perplexity API for content generation
- Payment processing and status tracking

## Project Structure
```
├── bot/                    # Telegram bot code
├── config/                 # Configuration and secrets
├── services/               # Business logic services
├── prompts/                # AI prompt templates
├── requirements.txt        # Python dependencies
└── README.md              # This file
```

## Setup
1. Install dependencies: `pip install -r requirements.txt`
2. Create `.env` file with required environment variables
3. Run the bot: `python -m bot.main`

## Environment Variables
- `TELEGRAM_BOT_TOKEN` - Telegram bot token
- `N8N_WEBHOOK_URL` - URL for n8n webhook
- `PERPLEXITY_API_KEY` - Perplexity API key
- `DATABASE_URL` - Database connection string
- `GOOGLE_SHEETS_CREDENTIALS` - Path to Google Sheets credentials file