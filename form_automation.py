import csv
import logging
import time
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException, WebDriverException

from config import FORM_URL, CSV_PATH, DB_NAME, MAX_RETRIES, LOG_FILE, LOG_LEVEL, LOG_FORMAT, SELENIUM_WAIT_TIMEOUT
from db_helper import DatabaseHelper

logging.basicConfig(filename=LOG_FILE, level=getattr(logging, LOG_LEVEL.upper()), format=LOG_FORMAT)
logger = logging.getLogger(__name__)

db_helper = DatabaseHelper(DB_NAME)
db_helper.initialize_db() 

def setup_driver():
    
    chrome_options = Options()
    chrome_options.add_experimental_option("detach", True)
 
    driver = webdriver.Chrome(options=chrome_options)
    wait = WebDriverWait(driver, SELENIUM_WAIT_TIMEOUT)
    return driver, wait
   

def fill_form_page1(driver, wait, row):
    logger.info(f"Attempting to fill page 1 for {row['first_name']} {row['last_name']}")

    input_field_locators = {
        'last_name': (By.XPATH, '(//input[@class="whsOnd zHQkBf" and @aria-labelledby="i1 i4"])'),
        'first_name': (By.XPATH, '(//input[@class="whsOnd zHQkBf"and @aria-labelledby="i6 i9"])'),
        'age': (By.XPATH, '(//input[@class="whsOnd zHQkBf" and @aria-labelledby="i22 i25"])')
    }

    for field_name, locator in input_field_locators.items():
        try:
            input_field = wait.until(EC.element_to_be_clickable(locator))
            input_field.send_keys(row[field_name])
            logger.debug(f"Filled {field_name} with: {row[field_name]}")
        except TimeoutException:
            logger.error(f"Timeout waiting for {field_name} field using locator: {locator}")
            raise

    gender = row['gender'].strip().lower()
    gender_mappings = {
        'male': (By.XPATH, '//div[@role="radio" and @data-value="Male"]'),
        'female': (By.XPATH, '//div[@role="radio" and @data-value="Female"]'),
    }
    wait.until(EC.element_to_be_clickable(gender_mappings[gender])).click()
       
   

    occupation = row['occupation'].strip().lower()

    occupation_mappings = {
        'software engineer': (By.ID, "i33"),
        'mechanical engineer': (By.ID, "i36"),
        'none of the above': (By.ID, "i39"),
        
    }
    wait.until(EC.element_to_be_clickable(occupation_mappings[occupation])).click()
 
    wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "l4V7wb"))).click()
   


def fill_form_page2_and_submit(driver, wait, row):
   

    wait.until(EC.element_to_be_clickable((By.XPATH, '//input[@type="date"]')))
    date_field = driver.find_element(By.CLASS_NAME,"whsOnd")
    date_field.send_keys(row['birth_date'])
    
    submit_button = wait.until(EC.element_to_be_clickable(( By.XPATH, '//div[@role="button"]//span[text()="إرسال"]')))
    submit_button.click()
   
    logger.info(f"✅ Submission successful for {row.get('first_name')} {row.get('last_name')}")

def run_automation():

    driver, wait = setup_driver()

    if not driver:
        logger.critical("Exiting due to WebDriver initialization failure.")
        exit()

    try:
        with open(CSV_PATH, newline='', encoding='utf-8') as csvfile:
            reader = csv.DictReader(csvfile)
            rows_to_process = list(reader)
        
    except FileNotFoundError:
        
        driver.quit()
        exit()
    except Exception as e:
        logger.critical(f"Error loading CSV file: {e}")
        driver.quit()
        exit()

    for original_row_index, row_data in enumerate(rows_to_process):
        retries_attempted = 0
        current_record_id = None
        error_type_for_db = None 

        db_data = {
            'last_name': row_data.get('last_name'),
            'first_name': row_data.get('first_name'),
            'gender': row_data.get('gender'),
            'age': row_data.get('age'),
            'occupation': row_data.get('occupation'),
            'birth_date': row_data.get('birth_date'),
            'status': 'pending',
            'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
            'retries_attempted': 0,
            'error_type': None 
        }

        current_record_id = db_helper.insert_submission(db_data)
        if current_record_id is None:
            logger.error(f"Failed to insert initial DB record for {row_data.get('first_name')} {row_data.get('last_name')}. Skipping this entry.")
            continue

        while retries_attempted <= MAX_RETRIES:
            status = 'error'
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            error_type_for_db = None 

            try:
                
                if driver is None or not driver.session_id:
                    logger.warning("WebDriver session is invalid or not active. Re-initializing WebDriver.")
                    driver, wait = setup_driver()
                    if driver is None: 
                        logger.critical(f"Failed to re-initialize WebDriver for {row_data.get('first_name')} {row_data.get('last_name')}. Cannot continue with this entry.")
                        status = 'critical_error' 
                        error_type_for_db = "WebDriver_Reinit_Failed"
                        break 
                
                driver.get(FORM_URL)
                logger.info(f"Processing entry {original_row_index + 1} ({row_data.get('first_name')} {row_data.get('last_name')}), Attempt {retries_attempted + 1}/{MAX_RETRIES + 1}")

                fill_form_page1(driver, wait, row_data)
                fill_form_page2_and_submit(driver, wait, row_data)

                status = 'success'
                logger.info(f"Successfully processed {row_data.get('first_name')} {row_data.get('last_name')} on attempt {retries_attempted + 1}.")
                break

            except (TimeoutException, NoSuchElementException) as e:
                
                error_type_for_db = type(e).__name__
                logger.error(f"❌ Error during submission for {row_data.get('first_name')} {row_data.get('last_name')} (Attempt {retries_attempted + 1}/{MAX_RETRIES + 1}): {error_type_for_db} - {e}")
                status = 'error'
                

            except WebDriverException as e:
                
                error_type_for_db = type(e).__name__
                logger.error(f"❌ WebDriver error for {row_data.get('first_name')} {row_data.get('last_name')} (Attempt {retries_attempted + 1}/{MAX_RETRIES + 1}): {error_type_for_db} - {e}")
                status = 'error'
                
                if driver:
                    try:
                        driver.quit()
                    except:
                        pass
                driver = None 
                wait = None

            except Exception as e:
                
                error_type_for_db = type(e).__name__
                logger.critical(f"An unexpected critical error occurred for {row_data.get('first_name')} {row_data.get('last_name')}: {error_type_for_db} - {e}")
                status = 'critical_error' 
                if driver: 
                    try:
                        driver.quit()
                    except:
                        pass
                driver = None 
                wait = None
                break 

            finally:
               
                if current_record_id:
                    
                    db_helper.update_submission_status(current_record_id, status, timestamp, retries_attempted, error_type_for_db)
                else:
                    logger.warning(f"Could not update DB record for {row_data.get('first_name')} {row_data.get('last_name')} as no ID was generated initially.")

                
                if status != 'critical_error' and retries_attempted < MAX_RETRIES:
                    logger.info(f"Retrying in 5 seconds...")
                    time.sleep(5)
                retries_attempted += 1

        
        if status != 'success':
            logger.error(f"Failed after {MAX_RETRIES} retries for {row_data.get('first_name')} {row_data.get('last_name')}. Final status: FAILED.")

    logger.info("Automation process completed.")
    if driver: 
        driver.quit()
        logger.info("WebDriver closed.")


if __name__ == "__main__":

     run_automation()
    