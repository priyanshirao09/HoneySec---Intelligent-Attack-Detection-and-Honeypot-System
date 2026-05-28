"""
SQL Injection Detection with Honeypot - MySQL Version
HoneySec - Multi-layer attack detection: ML + Regex
"""

from flask import Flask, render_template, request, redirect, url_for, session, flash
import joblib
import hashlib
import re
import smtplib
import threading
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from datetime import datetime
import os

from mysql_db_config import (
    authenticate_real_database,
    authenticate_honeypot_database,
    get_honeypot_users,
    log_attack,
    get_attack_logs,
    register_user,
    get_real_db_connection
)

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Load ML model
try:
    ml_model = joblib.load('models/sql_injection_model.pkl')
    vectorizer = joblib.load('models/vectorizer.pkl')
    print("[OK] ML Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")
    ml_model = None
    vectorizer = None

# Load email config
try:
    from email_config import EMAIL_CONFIG
    print("[OK] Email alert config loaded.")
except Exception as e:
    print(f"[WARN] Email config not found: {e}")
    EMAIL_CONFIG = {'enabled': False}


# ──────────────────────────────────────────────────────────────
# MULTI-LAYER ATTACK DETECTION
# Layer 1 – Regex: XSS, Cmd Injection, Path Traversal, LDAP, NoSQL, XML/XXE
# Layer 2 – ML:    SQL Injection (Random Forest)
# ──────────────────────────────────────────────────────────────

ATTACK_PATTERNS = {
    "XSS": [
        r"<\s*script",
        r"javascript\s*:",
        r"on\w+\s*=",
        r"<\s*img[^>]+onerror",
        r"<\s*iframe",
        r"alert\s*\(",
        r"document\s*\.",
        r"window\s*\.",
        r"eval\s*\(",
        r"<\s*svg",
        r"vbscript\s*:",
    ],
    "XML/XXE": [
        r"<!DOCTYPE",
        r"<!ENTITY",
        r"SYSTEM\s+['\"]file://",
        r"SYSTEM\s+['\"]http://",
        r"<!\[CDATA\[",
        r"file:///",
        r"expect://",
        r"php://",
    ],
    "Path Traversal": [
        r"\.\./",
        r"\.\.\\",
        r"%2e%2e%2f",
        r"%2e%2e/",
        r"\.\.%2f",
        r"/etc/passwd",
        r"/etc/hosts",
        r"/etc/shadow",
        r"/windows/system32",
        r"c:\\windows",
        r"boot\.ini",
    ],
    "LDAP Injection": [
        r"\*\)\s*\(",
        r"\*\)\s*\|",
        r"\*\)\s*&",
        r"\(\s*\|",
        r"\(\s*&",
        r"uid\s*=\s*\*",
        r"cn\s*=\s*\*",
        r"\)\s*\(\s*\|",
    ],
    "NoSQL Injection": [
        r"\$gt\s*:",
        r"\$lt\s*:",
        r"\$ne\s*:",
        r"\$or\s*:",
        r"\$where\s*:",
        r"\$regex\s*:",
        r"\$exists\s*:",
        r'"\$gt"',
        r'"\$lt"',
        r'"\$ne"',
        r'"\$or"',
        r"\{\s*\$",
    ],
    "Command Injection": [
        r";\s*(ls|dir|cat|whoami|id|pwd|echo|rm|wget|curl|bash|sh|cmd|powershell)",
        r"\|\s*(ls|dir|cat|whoami|id|pwd|echo|rm|wget|curl|bash|sh)",
        r"&&\s*(ls|dir|cat|whoami|id|pwd|echo|rm|wget|curl|bash|sh)",
        r"`[^`]+`",
        r"\$\([^)]+\)",
        r"/bin/bash",
        r"/bin/sh",
        r"cmd\.exe",
        r"powershell",
    ],
}



def detect_attack(value):
    """
    Multi-layer detection engine.
    Returns (is_malicious: bool, attack_type: str, confidence: float)
    """
    # Layer 1: Regex patterns
    for attack_type, patterns in ATTACK_PATTERNS.items():
        for pattern in patterns:
            if re.search(pattern, value, re.IGNORECASE):
                print(f"[DETECT] {attack_type} matched pattern: {pattern}")
                return True, attack_type, 1.0

    # Layer 2: ML model for SQL Injection
    if ml_model is not None and vectorizer is not None:
        try:
            vec  = vectorizer.transform([value])
            pred = ml_model.predict(vec)[0]
            conf = ml_model.predict_proba(vec)[0][pred]
            if pred:
                return True, "SQL Injection", float(conf)
        except Exception as e:
            print(f"ML detection error: {e}")

    return False, "None", 0.0


def detect_sql_injection(query):
    """Legacy wrapper used by older code paths."""
    is_mal, _, conf = detect_attack(query)
    return is_mal, conf


# ──────────────────────────────────────────────────────────────
# EMAIL ALERT SYSTEM
# ──────────────────────────────────────────────────────────────

def send_alert_email(attack_type, ip_address, username, payload, confidence, timestamp):
    """Send a rich HTML alert email to the admin."""
    cfg = EMAIL_CONFIG
    if not cfg.get('enabled', False):
        return
    raw_pw   = cfg.get('app_password', '')
    clean_pw = raw_pw.replace(' ', '')          # Gmail shows password with spaces — strip them
    if clean_pw in ('', 'YOUR_APP_PASSWORD_HERE', 'abcdefghijklmnop'):
        print("[WARN] Email alert skipped — App Password not configured in email_config.py")
        return

    try:
        msg = MIMEMultipart('alternative')
        msg['Subject'] = f'[HoneySec] {attack_type} Attack Detected!'
        msg['From']    = cfg['sender_email']
        msg['To']      = cfg['recipient_email']

        html = f"""
        <html><body style="margin:0;padding:0;background:#0d1117;font-family:Inter,Arial,sans-serif;">
        <div style="max-width:560px;margin:30px auto;border-radius:12px;overflow:hidden;
                    border:1px solid #30363d;">

          <!-- Header -->
          <div style="background:#ef4444;padding:20px 28px;">
            <h2 style="margin:0;color:#fff;font-size:1.1rem;letter-spacing:0.5px;">
              &#x1F6A8; HoneySec Attack Alert
            </h2>
          </div>

          <!-- Body -->
          <div style="background:#161b22;padding:28px;">
            <p style="color:#8b949e;font-size:0.85rem;margin:0 0 20px;">An attacker has been detected and redirected to the honeypot.</p>

            <table style="width:100%;border-collapse:collapse;">
              <tr style="border-bottom:1px solid #30363d;">
                <td style="padding:10px 0;color:#8b949e;font-size:0.82rem;width:38%;">Attack Type</td>
                <td style="padding:10px 0;color:#f87171;font-weight:700;font-size:0.9rem;">{attack_type}</td>
              </tr>
              <tr style="border-bottom:1px solid #30363d;">
                <td style="padding:10px 0;color:#8b949e;font-size:0.82rem;">IP Address</td>
                <td style="padding:10px 0;color:#e6edf3;font-family:monospace;">{ip_address}</td>
              </tr>
              <tr style="border-bottom:1px solid #30363d;">
                <td style="padding:10px 0;color:#8b949e;font-size:0.82rem;">Username Used</td>
                <td style="padding:10px 0;color:#fbbf24;font-family:monospace;font-size:0.85rem;">{username[:80]}</td>
              </tr>
              <tr style="border-bottom:1px solid #30363d;">
                <td style="padding:10px 0;color:#8b949e;font-size:0.82rem;">Payload</td>
                <td style="padding:10px 0;color:#e6edf3;font-family:monospace;font-size:0.82rem;">{payload[:120]}</td>
              </tr>
              <tr style="border-bottom:1px solid #30363d;">
                <td style="padding:10px 0;color:#8b949e;font-size:0.82rem;">Confidence</td>
                <td style="padding:10px 0;color:#34d399;">{confidence*100:.1f}%</td>
              </tr>
              <tr>
                <td style="padding:10px 0;color:#8b949e;font-size:0.82rem;">Timestamp</td>
                <td style="padding:10px 0;color:#e6edf3;font-size:0.82rem;">{timestamp}</td>
              </tr>
            </table>

            <div style="margin-top:24px;padding:14px;background:#0d1117;border-radius:8px;
                        border-left:3px solid #ef4444;">
              <p style="margin:0;color:#8b949e;font-size:0.8rem;">
                The attacker is now inside the honeypot and sees only fake data.
                Visit <a href='http://localhost:5000/admin/attacks'
                style='color:#2563eb;'>Attack Logs</a> for full details.
              </p>
            </div>
          </div>

          <!-- Footer -->
          <div style="background:#0d1117;padding:14px 28px;border-top:1px solid #30363d;">
            <p style="margin:0;color:#484f58;font-size:0.75rem;">HoneySec &mdash; Deception-Based Security System &mdash; Auto Alert</p>
          </div>
        </div>
        </body></html>
        """

        msg.attach(MIMEText(html, 'html'))

        with smtplib.SMTP(cfg['smtp_server'], cfg['smtp_port']) as server:
            server.ehlo()
            server.starttls()
            server.login(cfg['sender_email'], clean_pw)
            server.sendmail(cfg['sender_email'], cfg['recipient_email'], msg.as_string())

        print(f"[OK] Alert email sent to {cfg['recipient_email']}")

    except Exception as e:
        print(f"[WARN] Email alert failed: {e}")


def send_alert_async(attack_type, ip_address, username, payload, confidence, timestamp):
    """Fire-and-forget email in a daemon thread so the redirect isn't delayed."""
    t = threading.Thread(
        target=send_alert_email,
        args=(attack_type, ip_address, username, payload, confidence, timestamp),
        daemon=True
    )
    t.start()


# ──────────────────────────────────────────────────────────────
# ROUTES
# ──────────────────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username   = request.form.get('username', '')
        password   = request.form.get('password', '')
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent', '')
        timezone   = datetime.now().astimezone().tzname()

        u_mal, u_type, u_conf = detect_attack(username)
        p_mal, p_type, p_conf = detect_attack(password)

        if u_mal or p_mal:
            attack_type = u_type if u_mal else p_type
            confidence  = max(u_conf, p_conf)

            print("\n" + "="*60)
            print(f"[ALERT] {attack_type.upper()} ATTACK DETECTED!")
            print("="*60)
            print(f"IP Address : {ip_address}")
            print(f"Username   : {username}")
            print(f"Attack Type: {attack_type}")
            print(f"Confidence : {confidence*100:.1f}%")
            print("="*60 + "\n")

            log_attack(username, password, ip_address, user_agent, timezone, attack_type)

            # Fire email alert in background
            payload   = username if u_mal else password
            timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            send_alert_async(attack_type, ip_address, username, payload, confidence, timestamp)

            session['username'] = username
            session['is_honeypot'] = True
            return redirect(url_for('honeypot_dashboard'))

        else:
            user = authenticate_real_database(username, password)
            if user:
                session['username'] = user['username']
                session['email']    = user.get('email', '')
                session['role']     = user.get('role', 'user')
                session['is_honeypot'] = False
                print(f"[OK] User '{username}' logged in successfully")
                return redirect(url_for('dashboard'))
            else:
                flash('Invalid username or password', 'error')
                return render_template('login.html', error="Invalid credentials")

    return render_template('login.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username  = request.form.get('username', '')
        email     = request.form.get('email', '')
        password  = request.form.get('password', '')
        full_name = request.form.get('full_name', '')
        phone     = request.form.get('phone', '')
        ip_address = request.remote_addr
        user_agent = request.headers.get('User-Agent', '')
        timezone   = datetime.now().astimezone().tzname()

        results  = [detect_attack(f) for f in [username, email, password, full_name]]
        detected = [(mal, atype, conf) for mal, atype, conf in results if mal]

        if detected:
            attack_type = detected[0][1]
            print(f"\n[ALERT] {attack_type} ATTACK ON REGISTRATION!")
            log_attack(username, password, ip_address, user_agent, timezone,
                       f"{attack_type} - Registration")
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))

        success, message = register_user(username, email, password, full_name, phone, ip_address)
        if success:
            print(f"[OK] New user registered: {username}")
            flash('Registration successful! Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash(message, 'error')
            return render_template('register.html', error=message)

    return render_template('register.html')


@app.route('/dashboard')
def dashboard():
    if 'username' not in session or session.get('is_honeypot', False):
        return redirect(url_for('login'))
    return render_template('dashboard.html',
                           username=session.get('username'),
                           email=session.get('email'),
                           role=session.get('role'))


@app.route('/honeypot-dashboard')
def honeypot_dashboard():
    if 'username' not in session or not session.get('is_honeypot', False):
        return redirect(url_for('login'))

    fake_users_list = get_honeypot_users()
    fake_data = {
        'users': fake_users_list,
        'message': 'Access Granted - Sensitive Database'
    }
    print(f"[HONEYPOT] Attacker redirected. Showing {len(fake_users_list)} fake records.")
    return render_template('honeypot_dashboard.html',
                           username=session.get('username'),
                           data=fake_data)


@app.route('/admin/attacks')
def view_attacks():
    attacks = get_attack_logs(limit=50)
    print(f"[INFO] Displaying {len(attacks)} attack logs")
    return render_template('attacks.html', attacks=attacks)


@app.route('/admin/profiles')
def attacker_profiles():
    all_attacks = get_attack_logs(limit=200)
    profiles   = []
    seen_ips   = set()
    unique_ips = set()

    for attack in all_attacks:
        ip          = attack[1] if len(attack) > 1 else 'Unknown'
        username    = attack[2] if len(attack) > 2 else 'Unknown'
        attack_type = attack[5] if len(attack) > 5 else 'Unknown'
        user_agent  = attack[6] if len(attack) > 6 else 'Unknown'
        timestamp   = attack[0] if len(attack) > 0 else 'Unknown'

        unique_ips.add(ip)
        if ip not in seen_ips:
            seen_ips.add(ip)
            profiles.append((ip, username, attack_type, user_agent, timestamp))

    return render_template('attacker_profiles.html',
                           profiles=profiles,
                           beacon_count=0,
                           unique_ips=len(unique_ips))


@app.route('/export-record')
def export_record():
    username   = request.args.get('username', 'unknown')
    email      = request.args.get('email', '')
    cc         = request.args.get('cc', '')
    ssn        = request.args.get('ssn', '')
    salary     = request.args.get('salary', '')
    role       = request.args.get('role', '')
    now        = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    last_login = datetime.now().strftime('%Y-%m-%d')

    return render_template('export_record.html',
                           username=username, email=email,
                           cc=cc, ssn=ssn, salary=salary, role=role,
                           now=now, last_login=last_login)


@app.route('/logout')
def logout():
    username = session.get('username', 'Unknown')
    session.clear()
    print(f"[OK] User '{username}' logged out")
    return redirect(url_for('index'))


if __name__ == '__main__':
    print("\n" + "="*70)
    print("HONEYSEC - SQL Injection Detection with Deception-Based Security")
    print("="*70)
    print("Access the application at: http://127.0.0.1:5000")
    print("\nActive Detection Layers:")
    print("  [ML]    SQL Injection    - Random Forest Classifier")
    print("  [Regex] XSS              - Cross-Site Scripting patterns")
    print("  [Regex] Command Injection - Shell metacharacter patterns")
    print("  [Regex] Path Traversal   - Directory traversal patterns")
    print("  [Regex] LDAP Injection   - LDAP filter bypass patterns")
    print("  [Regex] NoSQL Injection  - MongoDB operator patterns")
    print("  [Regex] XML/XXE          - Entity injection patterns")
    print("="*70 + "\n")

    app.run(debug=True, host='0.0.0.0', port=5000)
