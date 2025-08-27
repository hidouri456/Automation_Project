import os
import logging
from db_helper import DatabaseHelper # Import your DatabaseHelper class
from config import DB_NAME, LOG_LEVEL # Import DB_NAME and LOG_LEVEL from config

# Configure logging for this script
logging.basicConfig(level=getattr(logging, LOG_LEVEL.upper()), format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def clear_submissions_table():
    db_helper = DatabaseHelper(DB_NAME)
    
    logger.info(f"Attempting to clear all records from the 'submissions' table in {DB_NAME}...")
    
    # You might want to ask for user confirmation before clearing
    confirm = input(f"Are you sure you want to delete ALL records from the 'submissions' table in '{DB_NAME}'? (yes/no): ").lower()
    
    if confirm == 'yes':
        success = db_helper.clear_table('submissions')
        if success:
            logger.info("Successfully cleared the 'submissions' table.")
        else:
            logger.error("Failed to clear the 'submissions' table.")
    else:
        logger.info("Operation cancelled by user. No records were deleted.")

if __name__ == "__main__":
    clear_submissions_table()