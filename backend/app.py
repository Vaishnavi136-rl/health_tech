from flask import Flask, jsonify
from flask_cors import CORS
from config import Config
from models.database import init_db
from routes.api import api

def create_app():
    """Application factory for Flask app"""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(Config)
    
    # Initialize extensions
    CORS(app, origins=app.config['CORS_ORIGINS'])
    db = init_db(app)
    
    # Register blueprints
    app.register_blueprint(api)
    
    # Error handlers
    @app.errorhandler(404)
    def not_found(error):
        return jsonify({'error': 'Not found'}), 404
    
    @app.errorhandler(500)
    def internal_error(error):
        return jsonify({'error': 'Internal server error'}), 500
    
    # Root endpoint
    @app.route('/')
    def index():
        return jsonify({
            'name': 'SmartCare AI Healthcare Platform',
            'version': '1.0.0',
            'status': 'running'
        })
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, host='0.0.0.0', port=5000)
