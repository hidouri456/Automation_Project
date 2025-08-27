import os
from dotenv import load_dotenv


load_dotenv()

FORM_URL = os.getenv("FORM_URL")
CSV_PATH = os.getenv("CSV_PATH")
DB_NAME = os.getenv("DB_NAME", "form_submissions.db") 
MAX_RETRIES = int(os.getenv("MAX_RETRIES", 3)) 

LOG_FILE = 'form_automation.log'
LOG_LEVEL = 'INFO'
LOG_FORMAT = '%(asctime)s - %(levelname)s - %(message)s'

SELENIUM_WAIT_TIMEOUT = 20