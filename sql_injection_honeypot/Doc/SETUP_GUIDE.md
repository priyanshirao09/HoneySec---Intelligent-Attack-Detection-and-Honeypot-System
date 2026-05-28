# 📖 Complete Setup Guide
## SQL Injection Detection with Honeypot

### Step-by-Step Installation Instructions

---

## 🔍 System Requirements

Before starting, ensure you have:

- ✅ Python 3.8 or higher installed
- ✅ pip (Python package manager)
- ✅ 500MB free disk space
- ✅ Web browser (Chrome, Firefox, Edge, Safari)
- ✅ Terminal/Command Prompt access

---

## 📥 Step 1: Extract Project Files

1. Extract the `sql_injection_honeypot` folder to your desired location
2. Open Terminal/Command Prompt
3. Navigate to the project directory:

**Windows:**
```cmd
cd C:\path\to\sql_injection_honeypot
```

**Linux/Mac:**
```bash
cd /path/to/sql_injection_honeypot
```

---

## 📦 Step 2: Install Python Dependencies

### Option A: Using requirements.txt (Recommended)

```bash
pip install -r requirements.txt
```

### Option B: Install packages individually

If Option A fails, install each package:

```bash
pip install Flask==3.0.0
pip install scikit-learn==1.3.2
pip install pandas==2.1.4
pip install numpy==1.26.2
pip install joblib==1.3.2
pip install Werkzeug==3.0.1
```

### For Linux Users:

If you encounter permission errors, use:

```bash
pip install -r requirements.txt --break-system-packages
```

### Verify Installation

```bash
python -c "import flask, sklearn, pandas; print('All packages installed successfully!')"
```

Expected output: `All packages installed successfully!`

---

## 🤖 Step 3: Train the Machine Learning Model

Run the training script:

```bash
python train_model.py
```

### What This Does:
- Creates a dataset of normal and malicious SQL queries
- Trains a Random Forest classifier
- Tests the model accuracy
- Saves the trained model to `models/` directory

### Expected Output:

```
SQL Injection Detection Model Training
============================================================
Creating training dataset...
Dataset size: 80 samples
Normal queries: 35
Malicious queries: 45

Creating TF-IDF features...
Training Random Forest model...

Model Evaluation:
Accuracy: 100.00%

Classification Report:
              precision    recall  f1-score   support

      Normal       1.00      1.00      1.00         7
SQL Injection       1.00      1.00      1.00         9

    accuracy                           1.00        16
   macro avg       1.00      1.00      1.00        16
weighted avg       1.00      1.00      1.00        16

Saving model and vectorizer...
Model saved successfully!
```

### Troubleshooting:

❌ **Error: "No module named sklearn"**
- Solution: `pip install scikit-learn`

❌ **Error: "No module named pandas"**
- Solution: `pip install pandas`

---

## 🗄️ Step 4: Setup Databases

Run the database setup script:

```bash
python setup_database.py
```

### What This Does:
- Creates `database/real_database.db` with legitimate users
- Creates `database/honeypot_database.db` with fake data
- Sets up attack logging tables
- Displays test credentials

### Expected Output:

```
======================================================================
SQL INJECTION HONEYPOT - DATABASE SETUP
======================================================================

Setting up REAL database...
✓ Real database setup completed!
  - Created 5 legitimate user accounts

Legitimate User Credentials:
--------------------------------------------------
  Username: admin           Password: admin123
  Username: john_doe        Password: password123
  Username: alice           Password: alice2024
  Username: bob             Password: bob_secure
  Username: demo            Password: demo123

Setting up HONEYPOT database...
✓ Honeypot database setup completed!
  - Created 5 fake user accounts with 'sensitive' data
  - Attack logging system ready

======================================================================
DATABASE CONTENTS
======================================================================

[REAL DATABASE - Protected]
----------------------------------------------------------------------
Username        Email                     Full Name                
----------------------------------------------------------------------
admin           admin@company.com         Administrator            
john_doe        john@company.com          John Doe                 
alice           alice@company.com         Alice Smith              
bob             bob@company.com           Bob Johnson              
demo            demo@company.com          Demo User                

[HONEYPOT DATABASE - Fake Data]
----------------------------------------------------------------------
Username            Email                     Credit Card         
----------------------------------------------------------------------
admin               admin@fake.com            4532-1234-5678-9012 
root                root@fake.com             5412-9876-5432-1098 
superuser           super@fake.com            4916-3456-7890-1234 
database_admin      dbadmin@fake.com          6011-2345-6789-0123 
system              system@fake.com           3782-8224-6310-005  
======================================================================

✓ All databases setup successfully!
```

### Verify Database Creation:

Check that these files exist:
- `database/real_database.db`
- `database/honeypot_database.db`

---

## 🚀 Step 5: Start the Web Application

Run the Flask application:

```bash
python app.py
```

### Expected Output:

```
======================================================================
SQL INJECTION DETECTION WITH HONEYPOT - WEB APPLICATION
======================================================================

Starting Flask server...
Access the application at: http://localhost:5000

Press CTRL+C to stop the server
======================================================================

✓ ML Model loaded successfully!
 * Serving Flask app 'app'
 * Debug mode: on
WARNING: This is a development server. Do not use it in a production deployment.
 * Running on all addresses (0.0.0.0)
 * Running on http://127.0.0.1:5000
 * Running on http://192.168.x.x:5000
Press CTRL+C to quit
 * Restarting with stat
 * Debugger is active!
```

### Server Status:
✅ Server is running when you see "Running on http://127.0.0.1:5000"

---

## 🌐 Step 6: Access the Application

1. Open your web browser
2. Navigate to: `http://localhost:5000`
3. You should see the home page

### Alternative URLs:
- `http://127.0.0.1:5000`
- `http://0.0.0.0:5000`

---

## 🧪 Step 7: Test the System

### Test 1: Normal Login (Legitimate User)

1. Click "Login to System" button
2. Enter credentials:
   ```
   Username: admin
   Password: admin123
   ```
3. Click "Login"
4. ✅ You should be redirected to the Real Dashboard
5. Verify you see your user information

### Test 2: SQL Injection Attack

1. Go back to login page
2. Try SQL injection:
   ```
   Username: ' OR '1'='1
   Password: anything
   ```
3. Click "Login"
4. 🍯 You should be redirected to Honeypot Dashboard
5. You'll see fake "sensitive" data

### Expected Console Output (Server):

When legitimate user logs in:
```
✓ Legitimate login attempt from 127.0.0.1
✓ User 'admin' authenticated successfully!
```

When attacker tries SQL injection:
```
============================================================
🚨 SQL INJECTION ATTACK DETECTED!
============================================================
IP Address: 127.0.0.1
Username: ' OR '1'='1
Password: anything
User Agent: Mozilla/5.0 ...
Detection Confidence: 100.00%
============================================================
```

### Test 3: View Attack Logs

1. Navigate to: `http://localhost:5000/admin/attacks`
2. You should see all detected attacks
3. Information includes:
   - Timestamp
   - IP Address
   - Attempted credentials
   - Attack payload
   - Timezone

---

## 📊 Step 8: Verify Everything Works

### Checklist:

- [ ] ML model files exist in `models/` folder
- [ ] Database files exist in `database/` folder
- [ ] Server starts without errors
- [ ] Home page loads at http://localhost:5000
- [ ] Login page works
- [ ] Legitimate users can log in
- [ ] SQL injection is detected
- [ ] Attackers are redirected to honeypot
- [ ] Attack logs are visible at `/admin/attacks`
- [ ] Console shows attack detection messages

---

## 🔧 Common Issues & Solutions

### Issue 1: "Port 5000 is already in use"

**Solution:**
```bash
# Kill the process using port 5000
# Windows:
netstat -ano | findstr :5000
taskkill /PID <process_id> /F

# Linux/Mac:
lsof -ti:5000 | xargs kill -9
```

Or change the port in `app.py`:
```python
app.run(debug=True, host='0.0.0.0', port=5001)  # Changed to 5001
```

### Issue 2: "ML Model not found"

**Error message:** `⚠ Warning: ML Model not found`

**Solution:**
Run the training script again:
```bash
python train_model.py
```

### Issue 3: "Database not found"

**Error message:** `no such table: users`

**Solution:**
Run the database setup again:
```bash
python setup_database.py
```

### Issue 4: Template not found

**Error message:** `jinja2.exceptions.TemplateNotFound`

**Solution:**
Verify folder structure:
```
sql_injection_honeypot/
├── templates/
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   └── ...
```

### Issue 5: CSS not loading

**Problem:** Page loads but has no styling

**Solution:**
Verify folder structure:
```
sql_injection_honeypot/
├── static/
│   └── css/
│       └── style.css
```

### Issue 6: Import errors

**Error message:** `ModuleNotFoundError: No module named 'flask'`

**Solution:**
```bash
pip install flask --break-system-packages
```

---

## 🎯 Testing SQL Injection Payloads

Try these in the username field:

### Basic Attacks:
```sql
' OR '1'='1
admin' --
' OR 1=1--
admin' #
```

### Advanced Attacks:
```sql
' UNION SELECT NULL--
'; DROP TABLE users--
admin' OR '1'='1'--
' UNION SELECT username, password FROM users--
```

### All should:
1. Trigger ML detection
2. Redirect to honeypot
3. Log attack information
4. Show console alert

---

## 📁 Verify File Structure

Your project should look like this:

```
sql_injection_honeypot/
│
├── app.py                      ✓ Main application
├── train_model.py              ✓ Model training
├── setup_database.py           ✓ Database setup
├── requirements.txt            ✓ Dependencies
├── README.md                   ✓ Documentation
├── SETUP_GUIDE.md             ✓ This guide
│
├── models/                     ✓ Created after Step 3
│   ├── sql_injection_model.pkl
│   └── vectorizer.pkl
│
├── database/                   ✓ Created after Step 4
│   ├── real_database.db
│   └── honeypot_database.db
│
├── templates/                  ✓ HTML files
│   ├── base.html
│   ├── index.html
│   ├── login.html
│   ├── dashboard.html
│   ├── honeypot_dashboard.html
│   └── attacks.html
│
├── static/                     ✓ Static files
│   └── css/
│       └── style.css
│
└── logs/                       ✓ Created automatically
    └── attack_log.txt
```

---

## 🎓 Project Demonstration Tips

### For Your Minor Project Presentation:

1. **Start Fresh:**
   - Delete `database/` and `logs/` folders
   - Run setup scripts from scratch
   - Shows working system setup

2. **Demonstrate Detection:**
   - First login with legitimate credentials (admin/admin123)
   - Show real dashboard
   - Logout

3. **Demonstrate Attack:**
   - Try SQL injection (' OR '1'='1)
   - Show honeypot redirection
   - Show fake data displayed

4. **Show Logging:**
   - Navigate to /admin/attacks
   - Show attack was logged
   - Explain logged information

5. **Explain ML Model:**
   - Show train_model.py
   - Explain training process
   - Show accuracy metrics

### Key Points to Highlight:

✨ Real-time ML-based detection
✨ Deception technology (honeypot)
✨ Comprehensive logging
✨ Protection of real database
✨ Industry-standard approach (SOC/Enterprise security)

---

## 🚦 Quick Start Summary

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Train ML model
python train_model.py

# 3. Setup databases
python setup_database.py

# 4. Run application
python app.py

# 5. Open browser
# Go to: http://localhost:5000
```

---

## 📞 Getting Help

If you encounter issues:

1. ✅ Check error messages carefully
2. ✅ Verify all files are present
3. ✅ Ensure Python version is 3.8+
4. ✅ Check port 5000 is not in use
5. ✅ Verify dependencies are installed
6. ✅ Re-run setup scripts if needed

---

## ✅ Success Criteria

Your system is working correctly if:

- [x] Server starts without errors
- [x] ML model loads successfully
- [x] Home page displays properly
- [x] Login with 'admin/admin123' shows real dashboard
- [x] SQL injection triggers honeypot
- [x] Console shows attack detection
- [x] Attack logs page shows attacks
- [x] All styling appears correctly

---

**🎉 Congratulations! Your SQL Injection Detection System is ready!**

---

*For detailed information, refer to README.md*
*For code documentation, see inline comments in source files*
