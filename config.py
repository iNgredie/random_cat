from dotenv import load_dotenv
import os

load_dotenv()

CAT_URL = os.getenv("CAT_URL")
TELEGRAM_BOT_TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")