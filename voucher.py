import logging
import os
import sys

# --- Installation Check and Attempt ---
try:
    from telegram import Update
    from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
    from datetime import datetime
except ImportError:
    print("The 'python-telegram-bot' library was not found. Attempting to install it now...")
    try:
        # Run the pip install command as a separate process
        os.system(f"{sys.executable} -m pip install python-telegram-bot")
        # Try importing again after installation
        from telegram import Update
        from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes
        from datetime import datetime
        print("Installation successful! The bot is now starting...")
    except Exception as e:
        print(f"Failed to install the required library. Error: {e}")
        print("Please install it manually by running: pip install python-telegram-bot")
        sys.exit(1)

# --- Remaining Bot Code ---

# Set up logging
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

# Your constant wallet address
WALLET_ADDRESS = "YOUR_CONSTANT_WALLET_ADDRESS"

# Path to your voucher template image
VOUCHER_TEMPLATE_PATH = "path/to/your/voucher_template.png"

async def generate_voucher_with_photo(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handles the /generate_voucher command by sending an image with a caption."""
    try:
        if not context.args:
            await update.message.reply_text("Please provide the voucher value. Example: /generate_voucher 500usd")
            return

        voucher_value = " ".join(context.args).strip()
        
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        caption_message = (
            f"💰 **Voucher Generated!** 💰\n\n"
            f"**Value:** {voucher_value}\n"
            f"**Wallet Address:** `{WALLET_ADDRESS}`\n"
            f"**Generated On:** {current_time}\n\n"
            f"Thank you for using our service!"
        )

        with open(VOUCHER_TEMPLATE_PATH, 'rb') as photo_file:
            await context.bot.send_photo(
                chat_id=update.effective_chat.id,
                photo=photo_file,
                caption=caption_message,
                parse_mode="MarkdownV2"
            )

    except FileNotFoundError:
        logging.error(f"Voucher template image not found at {VOUCHER_TEMPLATE_PATH}")
        await update.message.reply_text("Sorry, the voucher template could not be found.")
    except Exception as e:
        logging.error(f"An error occurred: {e}")
        await update.message.reply_text("Sorry, an error occurred while generating the voucher. Please try again.")

def main() -> None:
    """Starts the bot."""
    application = ApplicationBuilder().token('5481731023:AAHOztSSahuUbzajqTp81x3p7_s2tn_875c').build()
    application.add_handler(CommandHandler("generate_voucher", generate_voucher_with_photo))
    application.run_polling()

if __name__ == "__main__":
    main()
