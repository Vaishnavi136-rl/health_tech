"""
Initialize database with sample test data for SmartCare AI Platform
"""
import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from app import create_app
from models.database import db
from models.patient import Patient
from models.symptom import Symptom
from models.prediction import Prediction
from ai_engine.risk_calculator import RiskCalculator
from ai_engine.triage_classifier import TriageClassifier
import json

def create_sample_data():
    """Create sample patients with various risk levels"""
    
    # Sample patient data
    samples = [
        {
            'name': 'John Doe',
            'age': 55,
            'symptoms': {
                'fever': False,
                'cough': False,
                'chest_pain': True,
                'shortness_of_breath': True,
                'fatigue': False,
                'bp_systolic': 160,
                'bp_diastolic': 95,
                'heart_rate': 110,
                'temperature': 99.2,
                'oxygen_saturation': 89
            }
        },
        {
            'name': 'Jane Smith',
            'age': 32,
            'symptoms': {
                'fever': True,
                'cough': True,
                'chest_pain': False,
                'shortness_of_breath': False,
                'fatigue': True,
                'bp_systolic': 118,
                'bp_diastolic': 75,
                'heart_rate': 88,
                'temperature': 101.5,
                'oxygen_saturation': 97
            }
        },
        {
            'name': 'Robert Johnson',
            'age': 68,
            'symptoms': {
                'fever': False,
                'cough': False,
                'chest_pain': True,
                'shortness_of_breath': True,
                'fatigue': True,
                'bp_systolic': 155,
                'bp_diastolic': 92,
                'heart_rate': 95,
                'temperature': 98.8,
                'oxygen_saturation': 91
            }
        },
        {
            'name': 'Emily Davis',
            'age': 28,
            'symptoms': {
                'fever': False,
                'cough': False,
                'chest_pain': False,
                'shortness_of_breath': False,
                'fatigue': False,
                'bp_systolic': 115,
                'bp_diastolic': 75,
                'heart_rate': 72,
                'temperature': 98.4,
                'oxygen_saturation': 99
            }
        },
        {
            'name': 'Michael Wilson',
            'age': 45,
            'symptoms': {
                'fever': True,
                'cough': True,
                'chest_pain': False,
                'shortness_of_breath': True,
                'fatigue': True,
                'bp_systolic': 138,
                'bp_diastolic': 88,
                'heart_rate': 92,
                'temperature': 100.8,
                'oxygen_saturation': 94
            }
        },
        {
            'name': 'Sarah Brown',
            'age': 72,
            'symptoms': {
                'fever': False,
                'cough': False,
                'chest_pain': False,
                'shortness_of_breath': False,
                'fatigue': True,
                'bp_systolic': 142,
                'bp_diastolic': 88,
                'heart_rate': 78,
                'temperature': 98.6,
                'oxygen_saturation': 96
            }
        }
    ]
    
    risk_calc = RiskCalculator()
    
    print("Creating sample patients...")
    
    for sample in samples:
        # Create patient
        patient = Patient(
            name=sample['name'],
            age=sample['age']
        )
        db.session.add(patient)
        db.session.flush()
        
        print(f"  - Creating {sample['name']} (ID: {patient.patient_id})")
        
        # Create symptom record
        symptom = Symptom(
            patient_id=patient.patient_id,
            **sample['symptoms']
        )
        db.session.add(symptom)
        db.session.flush()
        
        # Calculate risk
        patient_data = {
            'age': patient.age,
            'bp_systolic': symptom.bp_systolic,
            'bp_diastolic': symptom.bp_diastolic,
            'oxygen_saturation': symptom.oxygen_saturation,
            'chest_pain': symptom.chest_pain,
            'temperature': symptom.temperature,
            'heart_rate': symptom.heart_rate,
            'cough': symptom.cough,
            'fever': symptom.fever
        }
        
        ai_result = risk_calc.calculate_risk(patient_data)
        triage_result = TriageClassifier.classify(ai_result['risk_score'])
        
        # Create prediction
        prediction = Prediction(
            patient_id=patient.patient_id,
            risk_score=ai_result['risk_score'],
            category=triage_result['category'],
            condition_prediction=ai_result['condition'],
            reasons=json.dumps(ai_result['reasons']),
            action_recommended=triage_result['action']
        )
        db.session.add(prediction)
        
        print(f"    Risk Score: {ai_result['risk_score']} - {triage_result['category']}")
    
    try:
        db.session.commit()
        print("\n✅ Sample data created successfully!")
        print(f"\nDatabase contains:")
        print(f"  - {Patient.query.count()} patients")
        print(f"  - {Symptom.query.count()} symptom records")
        print(f"  - {Prediction.query.count()} predictions")
    except Exception as e:
        db.session.rollback()
        print(f"\n❌ Error creating sample data: {e}")

if __name__ == '__main__':
    app = create_app()
    with app.app_context():
        # Drop existing tables
        db.drop_all()
        print("Dropped existing tables\n")
        
        # Create all tables
        db.create_all()
        print("Created database tables\n")
        
        # Create sample data
        create_sample_data()
