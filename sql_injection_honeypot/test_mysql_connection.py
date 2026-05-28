"""
MySQL Connection Test Script
Test your MySQL database connection
"""

import mysql.connector
from mysql.connector import Error

def test_mysql_connection():
    """Test connection to MySQL databases"""
    
    print("="*70)
    print("MYSQL CONNECTION TEST")
    print("="*70)
    
    # UPDATE THESE WITH YOUR MySQL SETTINGS
    mysql_config = {
        'host': '127.0.0.1',
        'port': 3306,
        'user': 'root',           # Change if different
        'password': 'honeypot123'     # Change to YOUR MySQL password
    }
    
    print("\nMySQL Configuration:")
    print(f"  Host: {mysql_config['host']}")
    print(f"  Port: {mysql_config['port']}")
    print(f"  User: {mysql_config['user']}")
    print(f"  Password: {'*' * len(mysql_config['password'])}")
    
    # Test connection
    print("\n" + "-"*70)
    print("Testing MySQL Server Connection...")
    print("-"*70)
    
    try:
        connection = mysql.connector.connect(**mysql_config)
        
        if connection.is_connected():
            print("✓ Connected to MySQL Server successfully!")
            
            db_info = connection.get_server_info()
            print(f"  MySQL Server version: {db_info}")
            
            connection.close()
        
    except Error as e:
        print(f"✗ Error connecting to MySQL: {e}")
        print("\nPossible solutions:")
        print("  1. Check if MySQL is running (XAMPP or MySQL service)")
        print("  2. Verify the password is correct")
        print("  3. Check if port 3306 is open")
        return False
    
    # Test Real Database
    print("\n" + "-"*70)
    print("Testing Real Database Connection...")
    print("-"*70)
    
    try:
        real_config = mysql_config.copy()
        real_config['database'] = 'real_user_database'
        
        connection = mysql.connector.connect(**real_config)
        cursor = connection.cursor()
        
        print("✓ Connected to 'real_user_database'")
        
        # Check tables
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"  Tables: {[table[0] for table in tables]}")
        
        # Check users
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
        print(f"  Total users: {count}")
        
        # Show sample users
        cursor.execute("SELECT username, email, role FROM users")
        users = cursor.fetchall()
        print("\n  Legitimate Users:")
        for username, email, role in users:
            print(f"    - {username} ({role}): {email}")
        
        cursor.close()
        connection.close()
        
    except Error as e:
        print(f"✗ Error: {e}")
        print("\nMake sure you created the database:")
        print("  CREATE DATABASE real_user_database;")
        return False
    
    # Test Honeypot Database
    print("\n" + "-"*70)
    print("Testing Honeypot Database Connection...")
    print("-"*70)
    
    try:
        honeypot_config = mysql_config.copy()
        honeypot_config['database'] = 'honeypot_fake_database'
        
        connection = mysql.connector.connect(**honeypot_config)
        cursor = connection.cursor()
        
        print("✓ Connected to 'honeypot_fake_database'")
        
        # Check tables
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        print(f"  Tables: {[table[0] for table in tables]}")
        
        # Check fake users
        cursor.execute("SELECT COUNT(*) FROM users")
        count = cursor.fetchone()[0]
        print(f"  Total fake users: {count}")
        
        # Show sample fake data
        cursor.execute("SELECT username, credit_card, ssn FROM users LIMIT 3")
        users = cursor.fetchall()
        print("\n  Fake Users (Honeypot Data):")
        for username, cc, ssn in users:
            print(f"    - {username}: CC {cc}, SSN {ssn}")
        
        cursor.close()
        connection.close()
        
    except Error as e:
        print(f"✗ Error: {e}")
        print("\nMake sure you created the database:")
        print("  CREATE DATABASE honeypot_fake_database;")
        return False
    
    # Success
    print("\n" + "="*70)
    print("✅ ALL TESTS PASSED!")
    print("="*70)
    print("\nYour MySQL databases are ready to use!")
    print("\nNext step: Update app.py to use MySQL instead of SQLite")
    print("="*70)
    
    return True


if __name__ == "__main__":
    print("""
╔══════════════════════════════════════════════════════════════════════╗
║               MYSQL CONNECTION TEST                                  ║
╚══════════════════════════════════════════════════════════════════════╝

Before running this test:
1. Make sure MySQL is running (XAMPP or MySQL service)
2. Update the password in this script (line 16)
3. Create the databases using the SQL commands in MYSQL_SETUP_GUIDE.txt

    """)
    
    input("Press Enter to start the test...")
    
    test_mysql_connection()
