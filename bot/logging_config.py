import logging
import os
from logging.handlers import RotatingFileHandler

def setup_logger(log_file="logs/trading_bot.log"):
    """
    Sets up the logger to output to both the console and a rotating file.
    """
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    
    logger = logging.getLogger("trading_bot")
    logger.setLevel(logging.INFO)

    # File handler with rotation (10 MB max, keep 5 backups)
    file_handler = RotatingFileHandler(log_file, maxBytes=10*1024*1024, backupCount=5)
    file_formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    file_handler.setFormatter(file_formatter)

    # Note: We won't add a stream handler for INFO level by default here 
    # to avoid cluttering the CLI output, as we use `rich` for CLI feedback.
    # But we can add a debug handler if needed.
    
    if not logger.handlers:
        logger.addHandler(file_handler)
        
    return logger

logger = setup_logger()
