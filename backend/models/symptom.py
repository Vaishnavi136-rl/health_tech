from models.database import db
from datetime import datetime

class Symptom(db.Model):
    __tablename__ = 'symptoms'
    
    symptom_id = db.Column(db.Integer, primary_key=True)
    patient_id = db.Column(db.Integer, db.ForeignKey('patients.patient_id'), nullable=False)
    
    # Symptoms (boolean)
    fever = db.Column(db.Boolean, default=False)
    cough = db.Column(db.Boolean, default=False)
    chest_pain = db.Column(db.Boolean, default=False)
    shortness_of_breath = db.Column(db.Boolean, default=False)
    fatigue = db.Column(db.Boolean, default=False)
    
    # Vitals
    bp_systolic = db.Column(db.Integer)  # e.g., 120
    bp_diastolic = db.Column(db.Integer)  # e.g., 80
    heart_rate = db.Column(db.Integer)  # bpm
    temperature = db.Column(db.Float)  # Fahrenheit
    oxygen_saturation = db.Column(db.Integer)  # percentage
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    def to_dict(self):
        return {
            'symptom_id': self.symptom_id,
            'patient_id': self.patient_id,
            'fever': self.fever,
            'cough': self.cough,
            'chest_pain': self.chest_pain,
            'shortness_of_breath': self.shortness_of_breath,
            'fatigue': self.fatigue,
            'bp_systolic': self.bp_systolic,
            'bp_diastolic': self.bp_diastolic,
            'heart_rate': self.heart_rate,
            'temperature': self.temperature,
            'oxygen_saturation': self.oxygen_saturation,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
