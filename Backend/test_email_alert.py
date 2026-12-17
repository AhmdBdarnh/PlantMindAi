"""
test_email_alert.py — Quick check that email alerts actually deliver.

Run from the Backend folder:
    python3 test_email_alert.py

It loads your .env, prints the config, then sends ONE real test email
synchronously so you see a clear PASS/FAIL with the exact SMTP error if any.
"""
from dotenv import load_dotenv
load_dotenv()

import telegram_alerts as ta


def main():
    print("── Email alert config ─────────────────────────────")
    print(f"  SMTP_HOST     : {ta.SMTP_HOST}:{ta.SMTP_PORT}")
    print(f"  Sender configured: {bool(ta.ALERT_EMAIL_FROM)}")
    print(f"  Recipient configured: {bool(ta.ALERT_EMAIL_TO)}")
    print(f"  Password configured: {bool(ta.ALERT_EMAIL_APP_PASSWORD)}")

    if not ta.EMAIL_ENABLED:
        print("\n✗ Email is DISABLED — set ALERT_EMAIL_FROM, ALERT_EMAIL_TO and ALERT_EMAIL_APP_PASSWORD in .env.")
        return

    print("\nSending a test email ...\n")

    subject = ta._build_subject("Email Test", "INFO")
    body    = ta._build_message(
        title          = "Email Test",
        message        = "This is a test alert from PlantMind AI. If you can read this, email alerts work!",
        severity       = "INFO",
        component      = "Email System",
        current_value  = None,
        allowed_range  = None,
        action_taken   = "Sent a test email",
        recommendation = "No action needed — this is only a test.",
        data           = {"Test": "OK", "Sent at": "now"},
    )

    # Call the sender SYNCHRONOUSLY so we get the real result / error here.
    ta._send_email_safe(subject, body, "INFO", "Email Test")

    print("\nIf you saw a line starting with '[Email] Sent' above → PASS. "
          "Check the recipient inbox and spam folder.")
    print("If you saw '[Email] ERROR' → check the SMTP settings and error type.")


if __name__ == "__main__":
    main()
