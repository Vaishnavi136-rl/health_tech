import os

class Config:
    # Flask Configuration
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'smartcare-dev-key-2024'
    
    # SQLAlchemy Configuration
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///smartcare.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    
    # Encryption Key (in production, use environment variable)
    ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY') or b'smartcare-encryption-key-32bytes!'
    
    # Admin Credentials for MVP
    ADMIN_USERNAME = 'doctor'
    ADMIN_PASSWORD = 'smartcare123'
    
    # CORS Configuration
    CORS_ORIGINS = ['http://localhost:5173', 'http://localhost:3000']
