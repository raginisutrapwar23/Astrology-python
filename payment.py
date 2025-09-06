from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime, timedelta
from app import db
from app.models import Payment, User
import stripe
import razorpay
import os

payment_bp = Blueprint('payment', __name__)

@payment_bp.route('/create-order', methods=['POST'])
@jwt_required()
def create_payment_order():
    """Create payment order"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['amount', 'payment_method']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Create payment record
        payment = Payment(
            user_id=user_id,
            amount=float(data['amount']),
            currency=data.get('currency', 'INR'),
            payment_method=data['payment_method'],
            subscription_type=data.get('subscription_type', 'monthly')
        )
        
        db.session.add(payment)
        db.session.commit()
        
        if data['payment_method'] == 'stripe':
            stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
            
            try:
                intent = stripe.PaymentIntent.create(
                    amount=int(float(data['amount']) * 100),  # Amount in paise
                    currency=data.get('currency', 'inr'),
                    metadata={
                        'payment_id': payment.id,
                        'user_id': user_id
                    }
                )
                
                payment.payment_id = intent.id
                db.session.commit()
                
                return jsonify({
                    'client_secret': intent.client_secret,
                    'payment_id': payment.id
                }), 200
                
            except stripe.error.StripeError as e:
                return jsonify({'error': f'Stripe error: {str(e)}'}), 400
        
        elif data['payment_method'] == 'razorpay':
            try:
                client = razorpay.Client(auth=(
                    os.getenv('RAZORPAY_KEY_ID'), 
                    os.getenv('RAZORPAY_KEY_SECRET')
                ))
                
                order = client.order.create({
                    'amount': int(float(data['amount']) * 100),  # Amount in paise
                    'currency': data.get('currency', 'INR'),
                    'payment_capture': 1,
                    'notes': {
                        'payment_id': payment.id,
                        'user_id': user_id
                    }
                })
                
                payment.payment_id = order['id']
                db.session.commit()
                
                return jsonify({
                    'order_id': order['id'],
                    'payment_id': payment.id,
                    'key': os.getenv('RAZORPAY_KEY_ID')
                }), 200
                
            except Exception as e:
                return jsonify({'error': f'Razorpay error: {str(e)}'}), 400
        
        else:
            return jsonify({'error': 'Invalid payment method'}), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@payment_bp.route('/verify', methods=['POST'])
@jwt_required()
def verify_payment():
    """Verify payment and activate subscription"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        if not data.get('payment_id'):
            return jsonify({'error': 'Payment ID is required'}), 400
        
        payment = Payment.query.get(data['payment_id'])
        if not payment or payment.user_id != user_id:
            return jsonify({'error': 'Payment not found'}), 404
        
        if payment.status == 'completed':
            return jsonify({'message': 'Payment already verified'}), 200
        
        # Verify payment based on payment method
        if payment.payment_method == 'stripe':
            stripe.api_key = os.getenv('STRIPE_SECRET_KEY')
            
            try:
                intent = stripe.PaymentIntent.retrieve(payment.payment_id)
                if intent.status == 'succeeded':
                    payment.status = 'completed'
                    activate_user_subscription(user_id, payment.subscription_type)
                    db.session.commit()
                    
                    return jsonify({
                        'message': 'Payment verified and subscription activated'
                    }), 200
                else:
                    return jsonify({'error': 'Payment not completed'}), 400
                    
            except stripe.error.StripeError as e:
                return jsonify({'error': f'Stripe verification failed: {str(e)}'}), 400
        
        elif payment.payment_method == 'razorpay':
            try:
                client = razorpay.Client(auth=(
                    os.getenv('RAZORPAY_KEY_ID'), 
                    os.getenv('RAZORPAY_KEY_SECRET')
                ))
                
                # Verify signature
                params_dict = {
                    'razorpay_order_id': payment.payment_id,
                    'razorpay_payment_id': data.get('razorpay_payment_id'),
                    'razorpay_signature': data.get('razorpay_signature')
                }
                
                client.utility.verify_payment_signature(params_dict)
                
                payment.status = 'completed'
                activate_user_subscription(user_id, payment.subscription_type)
                db.session.commit()
                
                return jsonify({
                    'message': 'Payment verified and subscription activated'
                }), 200
                
            except Exception as e:
                return jsonify({'error': f'Razorpay verification failed: {str(e)}'}), 400
        
        else:
            return jsonify({'error': 'Invalid payment method'}), 400
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

def activate_user_subscription(user_id, subscription_type):
    """Activate user subscription"""
    user = User.query.get(user_id)
    if user:
        user.subscription_status = 'active'
        user.subscription_start_date = datetime.utcnow()
        
        if subscription_type == 'monthly':
            user.subscription_end_date = datetime.utcnow() + timedelta(days=30)
        elif subscription_type == 'yearly':
            user.subscription_end_date = datetime.utcnow() + timedelta(days=365)
        else:
            user.subscription_end_date = datetime.utcnow() + timedelta(days=30)

@payment_bp.route('/history', methods=['GET'])
@jwt_required()
def payment_history():
    """Get user payment history"""
    try:
        user_id = get_jwt_identity()
        payments = Payment.query.filter_by(user_id=user_id).order_by(
            Payment.created_at.desc()
        ).all()
        
        payment_list = []
        for payment in payments:
            payment_list.append({
                'id': payment.id,
                'amount': payment.amount,
                'currency': payment.currency,
                'payment_method': payment.payment_method,
                'status': payment.status,
                'subscription_type': payment.subscription_type,
                'created_at': payment.created_at
            })
        
        return jsonify({'payments': payment_list}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500