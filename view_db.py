import os
from datetime import datetime
from db_helper import DatabaseHelper 
from config import DB_NAME, LOG_LEVEL 
import logging


logging.basicConfig(level=getattr(logging, LOG_LEVEL.upper()), format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def view_submissions_table():
    db_helper = DatabaseHelper(DB_NAME)
    
    
    records = db_helper.get_all_submissions()

    if not records:
        logger.info(f"No records found in the '{DB_NAME}' database's 'submissions' table.")
        return

    
    print("" * 140) 
    
    print(f"{'ID':<4} | {'Last Name':<15} | {'First Name':<15} | {'Gender':<8} | {'Age':<5} | {'Occupation':<20} | {'Birth Date':<12} | {'Status':<8} | {'Retries':<7} | {'Error Type':<20} | {'Timestamp':<19} - view_db.py:24")
    print("" * 140) # Increased length

    
    for record in records:
        
        (
            record_id, last_name, first_name, gender, age, occupation, 
            birth_date, status, timestamp, retries_attempted, error_type
        ) = record
        
       
        print(f"{record_id:<4} | {last_name:<15} | {first_name:<15} | {gender:<8} | {age:<5} | {occupation:<20} | {birth_date:<12} | {status:<8} | {retries_attempted:<7} | {str(error_type) if error_type else 'N/A':<20} | {timestamp:<19} - view_db.py:36")
    print("" * 140) 

if __name__ == "__main__":
    logger.info("Attempting to display content of 'submissions' table...")
    view_submissions_table()
    logger.info("Finished displaying table content.")