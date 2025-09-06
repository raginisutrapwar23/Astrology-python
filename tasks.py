from celery import Celery
from flask_mail import Message
from app import mail, db
from app.models import User
from datetime import datetime, timedelta

def send_password_reset_email(email, reset_token):
    """Send password reset email"""
    try:
        reset_link = f"https://yourapp.com/reset-password?token={reset_token}"
        
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Password Reset Request</title>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                .header {{ background-color: #4CAF50; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; background-color: #f9f9f9; }}
                .button {{ display: inline-block; padding: 12px 24px; background-color: #4CAF50; 
                          color: white; text-decoration: none; border-radius: 5px; margin: 20px 0; }}
                .footer {{ text-align: center; padding: 20px; font-size: 12px; color: #666; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h2>🌟 Astrology App - Password Reset</h2>
                </div>
                <div class="content">
                    <h3>Password Reset Request</h3>
                    <p>You requested a password reset for your astrology app account.</p>
                    <p>Click the button below to reset your password:</p>
                    <p><a href="{reset_link}" class="button">Reset Password</a></p>
                    <p>Or copy and paste this link in your browser:</p>
                    <p><code>{reset_link}</code></p>
                    <p><strong>This link will expire in 1 hour.</strong></p>
                    <p>If you didn't request this password reset, please ignore this email.</p>
                </div>
                <div class="footer">
                    <p>© 2024 Astrology App. All rights reserved.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        msg = Message(
            subject="🔐 Password Reset Request - Astrology App",
            recipients=[email],
            html=html_template
        )
        
        mail.send(msg)
        return True
        
    except Exception as e:
        print(f"Failed to send password reset email: {str(e)}")
        return False

def send_subscription_reminder(email, days_left):
    """Send subscription reminder email"""
    try:
        html_template = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <title>Subscription Reminder</title>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; color: #333; }}
                .container {{ max-width: 600px; margin: 0 auto; padding: 20px; }}
                .header {{ background-color: #FF9800; color: white; padding: 20px; text-align: center; }}
                .content {{ padding: 20px; background-color: #f9f9f9; }}
                .button {{ display: inline-block; padding: 12px 24px; background-color: #FF9800; 
                          color: white; text-decoration: none; border-radius: 5px; margin: 20px 0; }}
                .footer {{ text-align: center; padding: 20px; font-size: 12px; color: #666; }}
                .warning {{ background-color: #fff3cd; border: 1px solid #ffeaa7; padding: 15px; 
                           border-radius: 5px; margin: 15px 0; }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h2>⭐ Astrology App - Subscription Reminder</h2>
                </div>
                <div class="content">
                    <div class="warning">
                        <h3>🚨 Your subscription expires in {days_left} days</h3>
                    </div>
                    
                    <p>Don't miss out on your personalized astrological insights!</p>
                    
                    <p>Your astrology app subscription will expire soon. Renew now to continue enjoying:</p>
                    <ul>
                        <li>📊 Personalized birth chart analysis</li>
                        <li>🌟 Daily, weekly, and monthly horoscopes</li>
                        <li>💑 Compatibility reports</li>
                        <li>🔮 Expert astrologer consultations</li>
                        <li>📱 Unlimited report generation</li>
                    </ul>
                    
                    <p><a href="https://yourapp.com/subscription" class="button">Renew Subscription</a></p>
                    
                    <p>Questions? Contact our support team at support@astrologyapp.com</p>
                </div>
                <div class="footer">
                    <p>© 2024 Astrology App. All rights reserved.</p>
                </div>
            </div>
        </body>
        </html>
        """
        
        msg = Message(
            subject=f"⏰ Your subscription expires in {days_left} days - Astrology App",
            recipients=[email],
            html=html_template
        )
        
        mail.send(msg)
        return True
        
    except Exception as e:
        print(f"Failed to send subscription reminder: {str(e)}")
        return False
