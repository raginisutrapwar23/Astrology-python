from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from datetime import datetime
from app import db
from app.models import User

user_bp = Blueprint('user', __name__)

@user_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_user_profile():
    """Get user profile"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        profile_data = {
            'id': user.id,
            'email': user.email,
            'full_name': user.full_name,
            'phone': user.phone,
            'date_of_birth': user.date_of_birth.isoformat() if user.date_of_birth else None,
            'time_of_birth': user.time_of_birth.isoformat() if user.time_of_birth else None,
            'place_of_birth': user.place_of_birth,
            'subscription_status': user.subscription_status,
            'subscription_start_date': user.subscription_start_date.isoformat() if user.subscription_start_date else None,
            'subscription_end_date': user.subscription_end_date.isoformat() if user.subscription_end_date else None,
            'created_at': user.created_at.isoformat()
        }
        
        return jsonify({'user': profile_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@user_bp.route('/profile', methods=['PUT'])
@jwt_required()
def update_user_profile():
    """Update user profile"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        data = request.get_json()
        
        # Update allowed fields
        if 'full_name' in data:
            user.full_name = data['full_name']
        if 'phone' in data:
            user.phone = data['phone']
        if 'date_of_birth' in data:
            user.date_of_birth = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
        if 'time_of_birth' in data:
            user.time_of_birth = datetime.strptime(data['time_of_birth'], '%H:%M').time()
        if 'place_of_birth' in data:
            user.place_of_birth = data['place_of_birth']
        
        user.updated_at = datetime.utcnow()
        db.session.commit()
        
        return jsonify({
            'message': 'Profile updated successfully',
            'user': user.to_dict()
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@user_bp.route('/subscription', methods=['GET'])
@jwt_required()
def get_subscription_status():
    """Get user subscription status"""
    try:
        user_id = get_jwt_identity()
        user = User.query.get(user_id)
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        subscription_data = {
            'status': user.subscription_status,
            'start_date': user.subscription_start_date.isoformat() if user.subscription_start_date else None,
            'end_date': user.subscription_end_date.isoformat() if user.subscription_end_date else None,
            'days_remaining': None
        }
        
        if user.subscription_end_date and user.subscription_status == 'active':
            days_remaining = (user.subscription_end_date - datetime.utcnow()).days
            subscription_data['days_remaining'] = max(0, days_remaining)
        
        return jsonify({'subscription': subscription_data}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
