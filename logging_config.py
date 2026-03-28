from loguru import logger
import os

def setup_logging():
    logs_dir = os.path.join(os.path.dirname(__file__), "..", "logs")
    os.makedirs(logs_dir, exist_ok=True)

    log_path = os.path.join(logs_dir, "trading_bot.log")
    logger.add(log_path, rotation="1 MB", retention="7 days", level="INFO")
    return logger
