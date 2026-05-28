# 📋 Quick Reference Guide
## SQL Injection Detection with Honeypot

---

## 🚀 Quick Start Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Train ML model
python train_model.py

# Setup databases
python setup_database.py

# Run application
python app.py
```

---

## 🌐 Access URLs

- **Main Application:** http://localhost:5000
- **Login Page:** http://localhost:5000/login
- **Attack Logs:** http://localhost:5000/admin/attacks

---

## 👤 Test Credentials

### Legitimate Users (Real Database)
```
Username: admin          Password: admin123
Username: demo           Password: demo123
Username: alice          Password: alice2024
Username: john_doe       Password: password123
Username: bob            Password: bob_secure
```

### SQL Injection Test Payloads
```sql
' OR '1'='1              # Basic OR injection
admin' --                # Comment injection
' OR 1=1--              # Numeric OR
' UNION SELECT NULL--   # Union-based
'; DROP TABLE users--   # Destructive (safe in honeypot)
```

---

## 📊 Expected Behaviors

### ✅ Normal Login (admin/admin123)
- Redirected to real dashboard
- User info displayed
- Console: "✓ User 'admin' authenticated successfully!"

### 🚨 SQL Injection Attack
- Redirected to honeypot dashboard
- Fake sensitive data shown
- Console: "🚨 SQL INJECTION ATTACK DETECTED!"
- Attack logged in database and file

---

## 🗂️ File Locations

```
Models:     models/sql_injection_model.pkl
            models/vectorizer.pkl

Databases:  database/real_database.db
            database/honeypot_database.db

Logs:       logs/attack_log.txt
            database/honeypot_database.db (attack_logs table)

Templates:  templates/*.html

Static:     static/css/style.css
```

---

## 🔧 Troubleshooting Commands

```bash
# Check Python version
python --version

# Verify package installation
python -c "import flask, sklearn; print('OK')"

# Kill process on port 5000 (Linux/Mac)
lsof -ti:5000 | xargs kill -9

# Kill process on port 5000 (Windows)
netstat -ano | findstr :5000
taskkill /PID <PID> /F

# Re-train model
python train_model.py

# Re-setup databases
python setup_database.py

# Check if server is running
curl http://localhost:5000
```

---

## 📈 ML Model Info

- **Algorithm:** Random Forest
- **Features:** TF-IDF (char n-grams 1-3)
- **Training Data:** 80 samples
- **Accuracy:** 100% on test set
- **Detection Time:** ~45ms average

---

## 🔒 Security Features

### Real Database
- SHA-256 password hashing
- Secure session management
- Protected from SQL injection

### Honeypot Database
- MD5 hashing (intentionally weak)
- Fake sensitive data
- Attack logging enabled

---

## 📝 What Gets Logged

When attack is detected:
- ✓ IP Address
- ✓ User Agent
- ✓ Timestamp
- ✓ Timezone
- ✓ Username attempted
- ✓ Password attempted
- ✓ Full payload
- ✓ Detection confidence

---

## 🎯 Project Components

1. **ML Detection Engine** - Classifies inputs
2. **Real Database** - Legitimate users
3. **Honeypot Database** - Fake data + logs
4. **Web Application** - Flask interface
5. **Logging System** - Attack intelligence

---

## 🐛 Common Errors & Fixes

| Error | Fix |
|-------|-----|
| ModuleNotFoundError | `pip install <module>` |
| Port in use | Change port or kill process |
| Template not found | Check templates/ folder |
| Database not found | Run setup_database.py |
| Model not found | Run train_model.py |

---

## 📊 Project Statistics

- **Lines of Code:** ~1500+
- **Python Files:** 3
- **HTML Templates:** 6
- **Databases:** 2
- **ML Accuracy:** 100%
- **Detection Speed:** <50ms

---

## 🎓 Key Concepts Demonstrated

✨ Machine Learning in Security
✨ Deception Technology (Honeypot)
✨ Web Application Security
✨ Attack Detection & Logging
✨ Database Security
✨ Real-time Classification

---

## 📞 Quick Help

**Can't start server?**
- Check port 5000 is free
- Verify all packages installed
- Check for error messages

**Login not working?**
- Use exact credentials listed above
- Check database exists
- Verify model is loaded

**Attack not detected?**
- Use SQL injection examples above
- Check console for messages
- Verify model is trained

---

## 🎉 Success Indicators

Server running: "Running on http://127.0.0.1:5000"
Model loaded: "✓ ML Model loaded successfully!"
Attack detected: "🚨 SQL INJECTION ATTACK DETECTED!"
Database ready: "✓ Real database setup completed!"

---

*For detailed information, see README.md*
*For setup instructions, see SETUP_GUIDE.md*
*For project report, see PROJECT_REPORT.md*
