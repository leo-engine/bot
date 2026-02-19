import os
import logging
from telegram.ext import Application, CommandHandler

# Enable logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def start(update, context):
    """Handle /start command"""
    await update.message.reply_text('Hello! Simplest bot alive.')

async def help_command(update, context):
    """Handle /help command"""
    await update.message.reply_text('Send me /start to test me!')

def main():
    """Start the bot"""
    # Get token from environment variable
    token = os.getenv('TELEGRAM_TOKEN')
    
    if token is None:
        logger.error("TELEGRAM_TOKEN environment variable not set!")
        return
    
    # Create application
    application = Application.builder().token(token).build()
    
    # Add handlers
    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    
    # Run polling
    logger.info("Starting bot...")
    application.run_polling(allowed_updates=["message"])

if __name__ == '__main__':
    main()

