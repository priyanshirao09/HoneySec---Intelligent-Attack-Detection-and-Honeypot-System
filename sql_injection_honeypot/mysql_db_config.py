"""
MySQL Database Configuration
Replace SQLite connections with MySQL connections in app.py
"""

import mysql.connector
from mysql.connector import Error
import hashlib
import json
from datetime import datetime

# ============================================
# MYSQL CONFIGURATION
# ============================================
# UPDATE THESE WITH YOUR MySQL SETTINGS

MYSQL_CONFIG = {
    'host': '127.0.0.1',
    'port': 3306,
    'user': 'root',              # Change if different
    'password': 'honeypot123',       # ⚠️ CHANGE TO YOUR MySQL PASSWORD
}

REAL_DB_NAME = 'real_user_database'
HONEYPOT_DB_NAME = 'honeypot_fake_database'


# ============================================
# CONNECTION FUNCTIONS
# ============================================

def get_real_db_connection():
    """Get connection to real MySQL database"""
    try:
        config = MYSQL_CONFIG.copy()
        config['database'] = REAL_DB_NAME
        connection = mysql.connector.connect(**config)
        return connection
    except Error as e:
        print(f"[ERROR] Error connecting to real database: {e}")
        return None


def get_honeypot_db_connection():
    """Get connection to honeypot MySQL database"""
    try:
        config = MYSQL_CONFIG.copy()
        config['database'] = HONEYPOT_DB_NAME
        connection = mysql.connector.connect(**config)
        return connection
    except Error as e:
        print(f"[ERROR] Error connecting to honeypot database: {e}")
        return None


# ============================================
# AUTHENTICATION FUNCTIONS
# ============================================

def authenticate_real_database(username, password):
    """Authenticate user against real MySQL database"""
    try:
        connection = get_real_db_connection()
        if not connection:
            return None
        
        cursor = connection.cursor(dictionary=True)
        
        # Hash password with SHA-256
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        # Query database
        query = """
            SELECT username, email, full_name, role
            FROM users 
            WHERE username = %s AND password = %s
        """
        
        cursor.execute(query, (username, hashed_password))
        user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if user:
            print(f"[OK] User '{username}' authenticated successfully (Real DB)")
        
        return user
        
    except Error as e:
        print(f"[ERROR] Authentication error: {e}")
        return None


def authenticate_honeypot_database(username, password):
    """Query honeypot MySQL database (returns fake success)"""
    try:
        connection = get_honeypot_db_connection()
        if not connection:
            return None
        
        cursor = connection.cursor(dictionary=True)
        
        # Get fake user data
        query = """
            SELECT username, email, full_name, credit_card, ssn, 
                   bank_account, salary, address, phone, role
            FROM users 
            LIMIT 1
        """
        
        cursor.execute(query)
        fake_user = cursor.fetchone()
        
        cursor.close()
        connection.close()
        
        if fake_user:
            print(f"[OK] Honeypot: Retrieved fake user data")
        
        return fake_user
        
    except Error as e:
        print(f"[ERROR] Honeypot query error: {e}")
        return None


def get_honeypot_users():
    """Get all fake users from honeypot database for dashboard"""
    try:
        connection = get_honeypot_db_connection()
        if not connection:
            return []
        
        cursor = connection.cursor(dictionary=True)
        
        query = """
            SELECT username, email, credit_card, ssn, 
                   bank_account, salary, address, phone, full_name, role
            FROM users 
            LIMIT 10
        """
        
        cursor.execute(query)
        fake_users = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return fake_users
        
    except Error as e:
        print(f"[ERROR] Error fetching honeypot users: {e}")
        return []


# ============================================
# ATTACK LOGGING FUNCTIONS
# ============================================

"""
FIXED log_attack FUNCTION
Replace this function in mysql_db_config.py
"""

def log_attack(username, password, ip_address, user_agent, timezone, attack_type="SQL Injection"):
    """
    Log attack details to honeypot MySQL database AND text file
    FIXED VERSION - Now saves to both database and file
    """
    try:
        # ============================================
        # PART 1: LOG TO MYSQL DATABASE
        # ============================================
        connection = get_honeypot_db_connection()
        if connection:
            cursor = connection.cursor()
            
            # Additional info as JSON
            additional_info = json.dumps({
                'detection_method': 'ML Classifier',
                'timestamp': str(datetime.now())
            })
            
            # Insert attack log to MySQL
            query = """
                INSERT INTO attack_logs 
                (ip_address, user_agent, attack_payload, username_attempted, 
                 password_attempted, timezone, attack_type, additional_info)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
            """
            
            values = (
                ip_address,
                user_agent,
                f"{username} / {password}",
                username,
                password,
                timezone,
                attack_type,
                additional_info
            )
            
            cursor.execute(query, values)
            connection.commit()
            
            cursor.close()
            connection.close()
            
            print(f"[OK] Attack logged to MySQL database")
        
        # ============================================
        # PART 2: LOG TO TEXT FILE (FIXED!)
        # ============================================
        
        # Create logs directory if it doesn't exist
        import os
        os.makedirs('logs', exist_ok=True)
        
        # Prepare log entry
        log_entry = {
            'timestamp': str(datetime.now()),
            'ip_address': ip_address,
            'user_agent': user_agent,
            'username_attempted': username,
            'password_attempted': password,
            'attack_payload': f"{username} / {password}",
            'timezone': timezone,
            'attack_type': attack_type,
            'detection_method': 'ML Classifier'
        }
        
        # Write to file
        log_file_path = 'logs/attack_log.txt'
        
        try:
            with open(log_file_path, 'a', encoding='utf-8') as f:
                f.write(json.dumps(log_entry) + '\n')
            
            print(f"[OK] Attack logged to file: {log_file_path}")
            
        except Exception as file_error:
            print(f"[WARN] File logging failed: {file_error}")
            # Continue anyway - database logging succeeded
        
        return True
        
    except Error as e:
        print(f"[ERROR] Error logging attack: {e}")
        return False


# ============================================
# COMPLETE UPDATED mysql_db_config.py
# Copy this ENTIRE function to replace the old one
# ============================================


def get_attack_logs(limit=50):
    """Get recent attack logs from honeypot database"""
    try:
        connection = get_honeypot_db_connection()
        if not connection:
            return []
        
        cursor = connection.cursor()
        
        query = """
            SELECT timestamp, ip_address, username_attempted, 
                   password_attempted, timezone, attack_type,
                   user_agent, attack_payload
            FROM attack_logs
            ORDER BY timestamp DESC
            LIMIT %s
        """
        
        cursor.execute(query, (limit,))
        attacks = cursor.fetchall()
        
        cursor.close()
        connection.close()
        
        return attacks
        
    except Error as e:
        print(f"[ERROR] Error fetching attack logs: {e}")
        return []


# ============================================
# USER REGISTRATION FUNCTIONS
# ============================================

def register_user(username, email, password, full_name, phone, registration_ip):
    """Register a new user in the real database"""
    try:
        connection = get_real_db_connection()
        if not connection:
            return False, "Database connection failed"
        
        cursor = connection.cursor()
        
        # Check if username already exists
        cursor.execute("SELECT username FROM users WHERE username = %s", (username,))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return False, "Username already exists"
        
        # Check if email already exists
        cursor.execute("SELECT email FROM users WHERE email = %s", (email,))
        if cursor.fetchone():
            cursor.close()
            connection.close()
            return False, "Email already registered"
        
        # Hash password with SHA-256
        hashed_password = hashlib.sha256(password.encode()).hexdigest()
        
        # Insert new user
        query = """
            INSERT INTO users 
            (username, password, email, full_name, phone, role, is_active)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        
        values = (username, hashed_password, email, full_name, phone, 'user', True)
        
        cursor.execute(query, values)
        connection.commit()
        
        cursor.close()
        connection.close()
        
        print(f"[OK] User '{username}' registered successfully")
        return True, "Registration successful"
        
    except Error as e:
        print(f"[ERROR] Registration error: {e}")
        return False, f"Registration failed: {str(e)}"
