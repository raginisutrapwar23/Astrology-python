def register_blueprints(app):
    from app.routes.auth import auth_bp
    from app.routes.astrologer import astrologer_bp
    from app.routes.payment import payment_bp
    from app.routes.reports import reports_bp
    from app.routes.user import user_bp
    
    app.register_blueprint(auth_bp, url_prefix='/api/auth')
    app.register_blueprint(astrologer_bp, url_prefix='/api/astrologer')
    app.register_blueprint(payment_bp, url_prefix='/api/payment')
    app.register_blueprint(reports_bp, url_prefix='/api/reports')
    app.register_blueprint(user_bp, url_prefix='/api/user')