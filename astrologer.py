from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import db
from app.models import Astrologer

astrologer_bp = Blueprint('astrologer', __name__)

@astrologer_bp.route('/register', methods=['POST'])
def astrologer_register():
    """Astrologer registration endpoint"""
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['email', 'password', 'full_name']
        for field in required_fields:
            if not data.get(field):
                return jsonify({'error': f'{field} is required'}), 400
        
        # Check if astrologer already exists
        if Astrologer.query.filter_by(email=data['email']).first():
            return jsonify({'error': 'Email already registered'}), 400
        
        # Create new astrologer
        astrologer = Astrologer(
            email=data['email'].lower(),
            full_name=data['full_name'],
            phone=data.get('phone'),
            experience_years=data.get('experience_years'),
            specializations=data.get('specializations'),
            bio=data.get('bio'),
            consultation_fee=data.get('consultation_fee', 0.0)
        )
        
        astrologer.set_password(data['password'])
        
        db.session.add(astrologer)
        db.session.commit()
        
        return jsonify({
            'message': 'Astrologer registered successfully. Verification pending.',
            'astrologer_id': astrologer.id
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@astrologer_bp.route('/login', methods=['POST'])
def astrologer_login():
    """Astrologer login endpoint"""
    try:
        data = request.get_json()
        
        if not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Email and password required'}), 400
        
        astrologer = Astrologer.query.filter_by(email=data['email'].lower()).first()
        
        if astrologer and astrologer.check_password(data['password']):
            if not astrologer.is_verified:
                return jsonify({'error': 'Account not verified yet'}), 403
            
            if not astrologer.is_active:
                return jsonify({'error': 'Account is deactivated'}), 403
            
            access_token = create_access_token(identity=f"astrologer_{astrologer.id}")
            return jsonify({
                'message': 'Login successful',
                'access_token': access_token,
                'astrologer': astrologer.to_dict()
            }), 200
        
        return jsonify({'error': 'Invalid credentials'}), 401
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@astrologer_bp.route('/profile', methods=['GET'])
@jwt_required()
def get_astrologer_profile():
    """Get astrologer profile"""
    try:
        identity = get_jwt_identity()
        if not identity.startswith('astrologer_'):
            return jsonify({'error': 'Access denied'}), 403
        
        astrologer_id = int(identity.split('_')[1])
        astrologer = Astrologer.query.get(astrologer_id)
        
        if not astrologer:
            return jsonify({'error': 'Astrologer not found'}), 404
        
        return jsonify({'astrologer': astrologer.to_dict()}), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@astrologer_bp.route('/list', methods=['GET'])
def get_astrologers():
    """Get list of verified astrologers"""
    try:
        astrologers = Astrologer.query.filter_by(
            is_verified=True, 
            is_active=True
        ).all()
        
        return jsonify({
            'astrologers': [astrologer.to_dict() for astrologer in astrologers]
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500
