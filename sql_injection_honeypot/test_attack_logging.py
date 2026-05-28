"""
Test Attack Logging Script
Run this to verify both MySQL and file logging work
"""

import os
import sys
from datetime import datetime

# Test if logs directory exists
print("="*70)
print("TESTING ATTACK LOGGING")
print("="*70)

print("\n1. Checking logs directory...")
if os.path.exists('logs'):
    print("   ✓ logs/ directory exists")
else:
    print("   ✗ logs/ directory missing - creating it...")
    os.makedirs('logs', exist_ok=True)
    print("   ✓ logs/ directory created")

print("\n2. Checking attack_log.txt file...")
log_file = 'logs/attack_log.txt'
if os.path.exists(log_file):
    # Count lines
    with open(log_file, 'r') as f:
        lines = f.readlines()
    print(f"   ✓ attack_log.txt exists")
    print(f"   ✓ Contains {len(lines)} attack logs")
else:
    print("   ✗ attack_log.txt doesn't exist yet")
    print("   ✓ Will be created on first attack")

print("\n3. Testing file write permissions...")
try:
    test_content = f"Test log entry: {datetime.now()}\n"
    with open(log_file, 'a') as f:
        f.write(test_content)
    print("   ✓ Can write to attack_log.txt")
except Exception as e:
    print(f"   ✗ Cannot write to file: {e}")

print("\n4. Testing MySQL logging...")
try:
    from mysql_db_config import log_attack
    
    # Test attack log
    success = log_attack(
        username="test_user",
        password="test' OR '1'='1",
        ip_address="127.0.0.1",
        user_agent="Test Script",
        timezone="IST",
        attack_type="Test SQL Injection"
    )
    
    if success:
        print("   ✓ MySQL logging works!")
    else:
        print("   ✗ MySQL logging failed")
        
except Exception as e:
    print(f"   ✗ Error: {e}")

print("\n5. Verifying both logs updated...")

# Check MySQL
try:
    from mysql_db_config import get_attack_logs
    attacks = get_attack_logs(limit=1)
    if attacks:
        print(f"   ✓ Latest attack in MySQL: {attacks[0][0]}")
    else:
        print("   ⚠️  No attacks in MySQL yet")
except Exception as e:
    print(f"   ✗ MySQL check failed: {e}")

# Check file
try:
    with open(log_file, 'r') as f:
        lines = f.readlines()
    if lines:
        print(f"   ✓ Latest attack in file: {lines[-1][:50]}...")
    else:
        print("   ⚠️  No attacks in file yet")
except Exception as e:
    print(f"   ✗ File check failed: {e}")

print("\n" + "="*70)
print("TEST COMPLETE")
print("="*70)

print("\nIf you see errors:")
print("1. Make sure XAMPP MySQL is running")
print("2. Update the log_attack function in mysql_db_config.py")
print("3. Check file permissions on logs/ folder")
