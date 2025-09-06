from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Report, User
from app.utils.astrology import generate_astrology_report

reports_bp = Blueprint('reports', __name__)

@reports_bp.route('/generate', methods=['POST'])
@jwt_required()
def generate_report():
    """Generate astrology report"""
    try:
        user_id = get_jwt_identity()
        data = request.get_json()
        
        if not data.get('report_type'):
            return jsonify({'error': 'Report type is required'}), 400
        
        # Check user subscription
        user = User.query.get(user_id)
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        if user.subscription_status != 'active':
            return jsonify({
                'error': 'Active subscription required to generate reports'
            }), 403
        
        # Generate report content
        report_content = generate_astrology_report(
            report_type=data['report_type'],
            user_data={
                'date_of_birth': user.date_of_birth,
                'time_of_birth': user.time_of_birth,
                'place_of_birth': user.place_of_birth,
                'full_name': user.full_name
            }
        )
        
        # Create report record
        report = Report(
            user_id=user_id,
            report_type=data['report_type'],
            title=f"{data['report_type'].replace('_', ' ').title()} Report for {user.full_name}",
            content=report_content,
            astrologer_id=data.get('astrologer_id')
        )
        
        db.session.add(report)
        db.session.commit()
        
        return jsonify({
            'message': 'Report generated successfully',
            'report': {
                'id': report.id,
                'title': report.title,
                'type': report.report_type,
                'content': report.content,
                'created_at': report.created_at
            }
        }), 201
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/list', methods=['GET'])
@jwt_required()
def get_user_reports():
    """Get user's reports list"""
    try:
        user_id = get_jwt_identity()
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 10, type=int)
        report_type = request.args.get('type')
        
        query = Report.query.filter_by(user_id=user_id)
        
        if report_type:
            query = query.filter_by(report_type=report_type)
        
        reports = query.order_by(Report.created_at.desc()).paginate(
            page=page, per_page=per_page, error_out=False
        )
        
        return jsonify({
            'reports': [report.to_dict() for report in reports.items],
            'pagination': {
                'page': page,
                'per_page': per_page,
                'total': reports.total,
                'pages': reports.pages,
                'has_next': reports.has_next,
                'has_prev': reports.has_prev
            }
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/<int:report_id>', methods=['GET'])
@jwt_required()
def get_report_details(report_id):
    """Get specific report details"""
    try:
        user_id = get_jwt_identity()
        report = Report.query.filter_by(id=report_id, user_id=user_id).first()
        
        if not report:
            return jsonify({'error': 'Report not found'}), 404
        
        return jsonify({
            'id': report.id,
            'title': report.title,
            'type': report.report_type,
            'content': report.content,
            'status': report.status,
            'created_at': report.created_at,
            'astrologer_id': report.astrologer_id
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@reports_bp.route('/types', methods=['GET'])
def get_report_types():
    """Get available report types"""
    report_types = [
        {
            'type': 'birth_chart',
            'name': 'Birth Chart Analysis',
            'description': 'Detailed analysis of your birth chart including planetary positions'
        },
        {
            'type': 'daily',
            'name': 'Daily Horoscope',
            'description': 'Daily predictions and guidance based on current planetary movements'
        },
        {
            'type': 'weekly',
            'name': 'Weekly Forecast',
            'description': 'Weekly overview with key dates and opportunities'
        },
        {
            'type': 'monthly',
            'name': 'Monthly Horoscope',
            'description': 'Monthly predictions covering love, career, and financial outlook'
        },
        {
            'type': 'compatibility',
            'name': 'Compatibility Report',
            'description': 'Relationship compatibility analysis between two individuals'
        }
    ]
    
    return jsonify({'report_types': report_types}), 200