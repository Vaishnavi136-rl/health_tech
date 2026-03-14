from flask import Blueprint, request, jsonify
from models.database import db
from models.patient import Patient
from models.symptom import Symptom
from models.prediction import Prediction
from ai_engine.risk_calculator import RiskCalculator
from ai_engine.triage_classifier import TriageClassifier
import json

api = Blueprint('api', __name__)
risk_calc = RiskCalculator()

# ==================== Patient Registration ====================

@api.route('/api/patient/register', methods=['POST'])
def register_patient():
    """Register a new patient"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('name') or not data.get('age'):
            return jsonify({'error': 'Name and age are required'}), 400
        
        # Create patient
        patient = Patient(
            name=data['name'],
            age=int(data['age'])
        )
        
        db.session.add(patient)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'patient_id': patient.patient_id,
            'message': 'Patient registered successfully'
        }), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ==================== Symptom Submission ====================

@api.route('/api/symptoms/submit', methods=['POST'])
def submit_symptoms():
    """Submit patient symptoms and get AI prediction"""
    try:
        data = request.get_json()
        
        # Validate input
        if not data or not data.get('patient_id'):
            return jsonify({'error': 'Patient ID is required'}), 400
        
        patient_id = int(data['patient_id'])
        
        # Check if patient exists
        patient = Patient.query.get(patient_id)
        if not patient:
            return jsonify({'error': 'Patient not found'}), 404
        
        # Create symptom record
        symptom = Symptom(
            patient_id=patient_id,
            fever=data.get('fever', False),
            cough=data.get('cough', False),
            chest_pain=data.get('chest_pain', False),
            shortness_of_breath=data.get('shortness_of_breath', False),
            fatigue=data.get('fatigue', False),
            bp_systolic=int(data.get('bp_systolic', 120)),
            bp_diastolic=int(data.get('bp_diastolic', 80)),
            heart_rate=int(data.get('heart_rate', 72)),
            temperature=float(data.get('temperature', 98.6)),
            oxygen_saturation=int(data.get('oxygen_saturation', 98))
        )
        
        db.session.add(symptom)
        db.session.flush()  # Get symptom ID
        
        # Calculate AI risk prediction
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
        
        # Classify triage category
        triage_result = TriageClassifier.classify(ai_result['risk_score'])
        
        # Create prediction record
        prediction = Prediction(
            patient_id=patient_id,
            risk_score=ai_result['risk_score'],
            category=triage_result['category'],
            condition_prediction=ai_result['condition'],
            reasons=json.dumps(ai_result['reasons']),
            action_recommended=triage_result['action']
        )
        
        db.session.add(prediction)
        db.session.commit()
        
        # Return comprehensive result
        return jsonify({
            'success': True,
            'patient_id': patient_id,
            'patient_name': patient.name,
            'risk_score': ai_result['risk_score'],
            'prediction': ai_result['prediction'],
            'category': triage_result['category'],
            'color_code': triage_result['color_code'],
            'action': triage_result['action'],
            'condition': ai_result['condition'],
            'reasons': ai_result['reasons']
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'error': str(e)}), 500


# ==================== Get All Patients ====================

@api.route('/api/patients', methods=['GET'])
def get_patients():
    """Get all patients with their latest predictions"""
    try:
        patients = Patient.query.order_by(Patient.created_at.desc()).all()
        
        result = []
        for patient in patients:
            # Get latest prediction
            latest_prediction = Prediction.query.filter_by(
                patient_id=patient.patient_id
            ).order_by(Prediction.created_at.desc()).first()
            
            # Get latest symptoms
            latest_symptoms = Symptom.query.filter_by(
                patient_id=patient.patient_id
            ).order_by(Symptom.created_at.desc()).first()
            
            patient_data = patient.to_dict()
            if latest_prediction:
                patient_data.update(latest_prediction.to_dict())
            if latest_symptoms:
                patient_data['vitals'] = {
                    'bp': f"{latest_symptoms.bp_systolic}/{latest_symptoms.bp_diastolic}",
                    'heart_rate': latest_symptoms.heart_rate,
                    'temperature': latest_symptoms.temperature,
                    'oxygen': latest_symptoms.oxygen_saturation
                }
            
            result.append(patient_data)
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== Get Single Patient ====================

@api.route('/api/patient/<int:patient_id>', methods=['GET'])
def get_patient(patient_id):
    """Get detailed information for a specific patient"""
    try:
        patient = Patient.query.get(patient_id)
        if not patient:
            return jsonify({'error': 'Patient not found'}), 404
        
        # Get all symptoms
        symptoms = Symptom.query.filter_by(
            patient_id=patient_id
        ).order_by(Symptom.created_at.desc()).all()
        
        # Get all predictions
        predictions = Prediction.query.filter_by(
            patient_id=patient_id
        ).order_by(Prediction.created_at.desc()).all()
        
        result = {
            'patient': patient.to_dict(),
            'symptoms_history': [s.to_dict() for s in symptoms],
            'predictions_history': [p.to_dict() for p in predictions]
        }
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== Dashboard Statistics ====================

@api.route('/api/dashboard/stats', methods=['GET'])
def get_dashboard_stats():
    """Get statistics for doctor dashboard"""
    try:
        total_patients = Patient.query.count()
        emergency_count = Prediction.query.filter_by(category='Emergency').count()
        urgent_count = Prediction.query.filter_by(category='Urgent').count()
        routine_count = Prediction.query.filter_by(category='Routine').count()
        
        return jsonify({
            'total_patients': total_patients,
            'emergency_count': emergency_count,
            'urgent_count': urgent_count,
            'routine_count': routine_count
        }), 200
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500


# ==================== Health Check ====================

@api.route('/api/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({'status': 'healthy', 'message': 'SmartCare API is running'}), 200
