from models.database import db
from datetime import datetime

class Prediction(db.Model):
    __tablename__ = 'predictions'
    
    prediction_id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.patient_id'), nullable=False)
    
    # AI Prediction Results
    risk_score = db.Column(db.Float, nullable=False)  # 0.0 to 1.0
    category = db.Column(db.String(20), nullable=False)  # Emergency, Urgent, Routine
    condition_prediction = db.Column(db.String(100))  # e.g., "Cardiac Risk", "Respiratory Issue"
    reasons = db.Column(db.Text)  # JSON string of explainable AI reasons
    
    action_recommended = db.Column(db.String(200))  # e.g., "Call Ambulance"
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        import json
        return {
            'prediction_id': self.prediction_id,
            'patient_id': self.patient_id,
            'risk_score': self.risk_score,
            'category': self.category,
            'condition_prediction': self.condition_prediction,
            'reasons': json.loads(self.reasons) if self.reasons else [],
            'action_recommended': self.action_recommended,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
