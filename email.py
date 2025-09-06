import secrets
import string
from flask_mail import Message
from app import mail

def generate_reset_token():
    """Generate secure reset token"""
    return ''.join(secrets.choice(string.ascii_letters + string.digits) for i in range(32))

def send_email(to, subject, template):
    """Send email using Flask-Mail"""
    try:
        msg = Message(
            subject=subject,
            recipients=[to],
            html=template
        )
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Email sending failed: {str(e)}")
        return False
