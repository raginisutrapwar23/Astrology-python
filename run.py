from app import create_app, db

app = create_app()

@app.route('/')
def index():
    return {
        'message': 'Astrology Backend API',
        'version': '1.0.0',
        'status': 'running'
    }

@app.route('/health')
def health():
    return {'status': 'healthy'}, 200

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
