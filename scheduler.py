from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
from app import db
from app.models import User
from app.tasks import send_subscription_reminder
import atexit

def check_subscription_expiry():
    """Check for subscriptions expiring in 5 days and send reminders"""
    try:
        expiry_date = datetime.utcnow() + timedelta(days=5)
        
        expiring_users = User.query.filter(
            User.subscription_status == 'active',
            User.subscription_end_date <= expiry_date,
            User.subscription_end_date > datetime.utcnow()
        ).all()
        
        for user in expiring_users:
            days_left = (user.subscription_end_date - datetime.utcnow()).days
            if days_left > 0:
                send_subscription_reminder(user.email, days_left)
                print(f"Reminder sent to {user.email} - {days_left} days left")
        
        print(f"Subscription expiry check completed. Found {len(expiring_users)} expiring subscriptions.")
        
    except Exception as e:
        print(f"Error in check_subscription_expiry: {str(e)}")

def deactivate_expired_subscriptions():
    """Deactivate expired subscriptions"""
    try:
        expired_users = User.query.filter(
            User.subscription_status == 'active',
            User.subscription_end_date <= datetime.utcnow()
        ).all()
        
        for user in expired_users:
            user.subscription_status = 'expired'
            print(f"Deactivated subscription for user: {user.email}")
        
        if expired_users:
            db.session.commit()
        
        print(f"Expired subscription check completed. Deactivated {len(expired_users)} subscriptions.")
        
    except Exception as e:
        print(f"Error in deactivate_expired_subscriptions: {str(e)}")

def init_scheduler(app):
    """Initialize background scheduler"""
    scheduler = BackgroundScheduler()
    
    # Check for expiring subscriptions every day at 9:00 AM
    scheduler.add_job(
        func=check_subscription_expiry,
        trigger="cron",
        hour=9,
        minute=0,
        id='subscription_expiry_check'
    )
    
    # Check for expired subscriptions every hour
    scheduler.add_job(
        func=deactivate_expired_subscriptions,
        trigger="interval",
        hours=1,
        id='expired_subscription_check'
    )
    
    scheduler.start()
    
    # Shut down the scheduler when exiting the app
    atexit.register(lambda: scheduler.shutdown())
    
    return scheduler


# celery_worker.py (Create this file in root directory)
from app import create_app, celery

app, celery = create_app()

if __name__ == '__main__':
    celery.start()
