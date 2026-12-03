
import os
import logging
from rubpy.bot import BotClient

logging.basicConfig(level=logging.INFO)

TOKEN = os.getenv("RUBIKA_TOKEN")

if not TOKEN:
    raise RuntimeError("RUBIKA_TOKEN is missing")

app = BotClient(TOKEN)

if __name__ == "__main__":
    logging.info("BODYGUARD is starting...")
    app.run()
