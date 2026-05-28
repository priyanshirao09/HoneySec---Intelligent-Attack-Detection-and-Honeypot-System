"""
HoneySec - Email Test Script
Run this to diagnose email sending issues.
"""
import smtplib
import sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

from email_config import EMAIL_CONFIG

cfg = EMAIL_CONFIG

print("=" * 55)
print("  HoneySec Email Diagnostics")
print("=" * 55)

# ── Check config values ──────────────────────────────────────
print("\n[1] Checking config...")
print(f"    enabled       : {cfg.get('enabled')}")
print(f"    sender_email  : {cfg.get('sender_email')}")
print(f"    recipient     : {cfg.get('recipient_email')}")
raw_pw = cfg.get('app_password', '')
clean_pw = raw_pw.replace(' ', '')
print(f"    app_password  : {'(not set)' if not clean_pw or clean_pw == 'abcdefghijklmnop' else '*** set (' + str(len(clean_pw)) + ' chars) ***'}")

if not clean_pw or clean_pw in ('abcdefghijklmnop', 'YOURAPPLICATIONPASSWORDHERE'):
    print("\n[ERROR] App password is still the placeholder!")
    print("  You need to generate a REAL Gmail App Password:")
    print("  -> https://myaccount.google.com/apppasswords")
    print("  -> Create one, copy it, paste it in email_config.py")
    sys.exit(1)

if len(clean_pw) != 16:
    print(f"\n[WARN] App password is {len(clean_pw)} chars — expected 16.")
    print("  Make sure you copied the full App Password from Google.")

# ── Test SMTP connection ─────────────────────────────────────
print("\n[2] Testing SMTP connection to smtp.gmail.com:587 ...")
try:
    server = smtplib.SMTP('smtp.gmail.com', 587, timeout=10)
    server.ehlo()
    server.starttls()
    print("    [OK] TLS handshake successful")

    print("\n[3] Logging in with App Password...")
    server.login(cfg['sender_email'], clean_pw)
    print("    [OK] Login successful!")

    # ── Send test email ──────────────────────────────────────
    print("\n[4] Sending test email...")
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    from datetime import datetime

    msg = MIMEMultipart('alternative')
    msg['Subject'] = '[HoneySec] Test Alert - Email Working!'
    msg['From']    = cfg['sender_email']
    msg['To']      = cfg['recipient_email']

    html = f"""
    <html><body style="font-family:Arial,sans-serif;background:#0d1117;padding:20px;">
    <div style="max-width:500px;margin:auto;background:#161b22;border-radius:10px;
                border:1px solid #30363d;overflow:hidden;">
      <div style="background:#10b981;padding:16px 24px;">
        <h2 style="margin:0;color:#fff;font-size:1rem;">HoneySec - Email Test Successful!</h2>
      </div>
      <div style="padding:24px;">
        <p style="color:#e6edf3;">Your email alerts are now working correctly.</p>
        <p style="color:#8b949e;font-size:0.85rem;">
          Tested at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </p>
        <p style="color:#8b949e;font-size:0.85rem;">
          When an attacker is detected, you will receive an alert just like this one.
        </p>
      </div>
    </div>
    </body></html>
    """
    msg.attach(MIMEText(html, 'html'))
    server.sendmail(cfg['sender_email'], cfg['recipient_email'], msg.as_string())
    server.quit()

    print(f"    [OK] Test email sent to {cfg['recipient_email']}")
    print("\n[DONE] Check your inbox (and spam folder)!")

except smtplib.SMTPAuthenticationError as e:
    print(f"\n[AUTH ERROR] {e}")
    print("\n  Possible causes:")
    print("  1. The App Password is wrong or expired — generate a new one")
    print("  2. You entered your regular Gmail password — use App Password instead")
    print("  3. 2-Step Verification is not enabled on your Google account")
    print("\n  Fix: https://myaccount.google.com/apppasswords")

except smtplib.SMTPConnectError as e:
    print(f"\n[CONNECT ERROR] {e}")
    print("  Check your internet connection and firewall settings.")

except Exception as e:
    print(f"\n[ERROR] {type(e).__name__}: {e}")
