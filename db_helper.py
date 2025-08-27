import sqlite3
import logging


class DatabaseHelper:
    def __init__(self, db_name):
        self.db_name = db_name
        self.conn = None
        self.cursor = None
       

    def _connect(self):
       
            self.conn = sqlite3.connect(self.db_name)
            self.cursor = self.conn.cursor()
            
       

    def _disconnect(self):
        if self.conn:
            self.conn.close()
            self.conn = None
            self.cursor = None
            

    def initialize_db(self):
        self._connect()
        if self.conn:
            try:
                self.cursor.execute('''
                    CREATE TABLE IF NOT EXISTS submissions (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        last_name TEXT NOT NULL,
                        first_name TEXT NOT NULL,
                        gender TEXT,
                        age INTEGER,
                        occupation TEXT,
                        birth_date TEXT,
                        status TEXT,
                        timestamp TEXT,
                        retries_attempted INTEGER,
                        -- NEW COLUMN FOR ERROR TYPE
                        error_type TEXT
                    )
                ''')
                self.conn.commit()
                

               
                self.cursor.execute("PRAGMA table_info(submissions);")
                columns = [col[1] for col in self.cursor.fetchall()]
                if 'error_type' not in columns:
                    self.cursor.execute("ALTER TABLE submissions ADD COLUMN error_type TEXT;")
                    self.conn.commit()
                   
                
            finally:
                self._disconnect()

    
    def insert_submission(self, data):
        self._connect()
        if self.conn:
            try:
                self.cursor.execute('''
                    INSERT INTO submissions (
                        last_name, first_name, gender, age, occupation, birth_date,
                        status, timestamp, retries_attempted, error_type
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    data.get('last_name'),
                    data.get('first_name'),
                    data.get('gender'),
                    data.get('age'),
                    data.get('occupation'),
                    data.get('birth_date'),
                    data.get('status'),
                    data.get('timestamp'),
                    data.get('retries_attempted', 0),
                    data.get('error_type') 
                ))
                self.conn.commit()
                row_id = self.cursor.lastrowid
                
                return row_id
           
            finally:
                self._disconnect()
        return None

    
    def update_submission_status(self, record_id, status, timestamp, retries_attempted, error_type=None):
        self._connect()
        if self.conn:
            try:
                self.cursor.execute('''
                    UPDATE submissions
                    SET status = ?, timestamp = ?, retries_attempted = ?, error_type = ?
                    WHERE id = ?
                ''', (status, timestamp, retries_attempted, error_type, record_id)) # error_type added here
                self.conn.commit()
                if self.cursor.rowcount > 0:
                   
                    return True
                else:
                   
                    return False
            except sqlite3.Error as e:
               
                return False
            finally:
                self._disconnect()
        return False

   
    def get_all_submissions(self):
        """
        Retrieves all submission records from the database.
        Returns:
            list of tuples: A list of all records, or an empty list if an error occurs.
        """
        self._connect()
        if self.conn:
            try:
                self.cursor.execute('SELECT * FROM submissions')
                records = self.cursor.fetchall()
                
                return records
            except sqlite3.Error as e:
                
                return []
            finally:
                self._disconnect()
        return []

    def delete_submission(self, record_id):
        """
        Deletes a submission record from the database.
        Args:
            record_id (int): The ID of the record to delete.
        Returns:
            bool: True if deletion successful, False otherwise.
        """
        self._connect()
        if self.conn:
            try:
                self.cursor.execute('DELETE FROM submissions WHERE id = ?', (record_id,))
                self.conn.commit()
                if self.cursor.rowcount > 0:
                    
                    return True
                else:
                    
                    return False
            except sqlite3.Error as e:
              
                return False
            finally:
                self._disconnect()
        return False

    

    def clear_table(self, table_name='submissions'):
        """
        Deletes all records from a specified table.
        Args:
            table_name (str): The name of the table to clear. Defaults to 'submissions'.
        Returns:
            bool: True if deletion successful, False otherwise.
        """
        self._connect()
        if self.conn:
            try:
                if table_name not in ['submissions']: 
                  
                    return False

                self.cursor.execute(f"DELETE FROM {table_name}")
                self.conn.commit()
                
                return True
            except sqlite3.Error as e:
               
                return False
            finally:
                self._disconnect()
        return False

