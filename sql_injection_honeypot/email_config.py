# ============================================================
# HoneySec - Email Alert Configuration
# ============================================================
# SETUP REQUIRED (one-time):
#
# Gmail requires an "App Password" — NOT your regular password.
# Steps:
#   1. Go to: https://myaccount.google.com/security
#   2. Enable 2-Step Verification (if not already done)
#   3. Go to: https://myaccount.google.com/apppasswords
#   4. Create a new App Password → select "Mail" → "Windows Computer"
#   5. Copy the 16-character password (e.g. "abcd efgh ijkl mnop")
#   6. Paste it below (remove spaces)
# ============================================================

EMAIL_CONFIG = {
    'enabled': True,                          # Set False to disable alerts
    'sender_email': 'priyanshirao.gls@gmail.com',
    'recipient_email': 'priyanshirao.gls@gmail.com',
    'app_password': 'hhfh tkhv szrw owtq', # Replace with 16-char App Password
    'smtp_server': 'smtp.gmail.com',
    'smtp_port': 587,
}
