import json
from sklearn.linear_model import LogisticRegression
import numpy as np

class RiskCalculator:
    """
    AI-powered risk calculator using rule-based system + logistic regression
    """
    
    def __init__(self):
        # Risk factor weights for rule-based scoring
        self.risk_factors = {
            'age_over_50': 0.10,
            'age_over_65': 0.15,
            'high_bp': 0.15,        # >140/90
            'low_oxygen': 0.20,     # <93%
            'chest_pain': 0.20,
            'high_temp': 0.10,      # >102°F
            'rapid_heart_rate': 0.10  # >100 bpm
        }
        
        # Train a simple logistic regression model for demonstration
        self._train_model()
    
    def _train_model(self):
        """Train logistic regression on synthetic medical data"""
        # Synthetic training data (features: age, bp, oxygen, chest_pain, temp, heart_rate)
        X_train = np.array([
            [30, 120, 98, 0, 98.6, 70],   # Healthy
            [45, 130, 96, 0, 99.5, 80],   # Mild risk
            [55, 150, 92, 1, 101, 95],    # High risk
            [70, 160, 89, 1, 102, 110],   # Emergency
            [35, 125, 97, 0, 98.8, 72],   # Healthy
            [60, 155, 91, 1, 100.5, 100], # High risk
            [40, 135, 95, 0, 99.0, 85],   # Moderate
            [65, 165, 88, 1, 103, 115],   # Emergency
            [25, 115, 99, 0, 98.4, 68],   # Very healthy
            [50, 145, 93, 0, 100, 90],    # Moderate risk
        ])
        
        # Labels: 0=low risk, 1=high risk
        y_train = np.array([0, 0, 1, 1, 0, 1, 0, 1, 0, 0])
        
        self.model = LogisticRegression(random_state=42)
        self.model.fit(X_train, y_train)
    
    def calculate_risk(self, patient_data):
        """
        Calculate health risk score and generate explainable reasons
        
        Args:
            patient_data: dict with age, symptoms, and vitals
            
        Returns:
            dict with risk_score, reasons, and prediction
        """
        reasons = []
        raw_score = 0.0
        
        # Extract data
        age = patient_data.get('age', 0)
        bp_systolic = patient_data.get('bp_systolic', 120)
        bp_diastolic = patient_data.get('bp_diastolic', 80)
        oxygen = patient_data.get('oxygen_saturation', 98)
        chest_pain = patient_data.get('chest_pain', False)
        temp = patient_data.get('temperature', 98.6)
        heart_rate = patient_data.get('heart_rate', 72)
        
        # Age factors
        if age > 65:
            raw_score += self.risk_factors['age_over_65']
            reasons.append(f"Age > 65 ({age} years)")
        elif age > 50:
            raw_score += self.risk_factors['age_over_50']
            reasons.append(f"Age > 50 ({age} years)")
        
        # Blood pressure
        if bp_systolic > 140 or bp_diastolic > 90:
            raw_score += self.risk_factors['high_bp']
            reasons.append(f"High blood pressure ({bp_systolic}/{bp_diastolic})")
        
        # Oxygen saturation
        if oxygen < 93:
            raw_score += self.risk_factors['low_oxygen']
            reasons.append(f"Low oxygen level ({oxygen}%)")
        elif oxygen < 95:
            raw_score += 0.05
            reasons.append(f"Borderline oxygen level ({oxygen}%)")
        
        # Chest pain
        if chest_pain:
            raw_score += self.risk_factors['chest_pain']
            reasons.append("Chest pain reported")
        
        # Temperature
        if temp > 102:
            raw_score += self.risk_factors['high_temp']
            reasons.append(f"High fever ({temp}°F)")
        elif temp > 100:
            raw_score += 0.05
            reasons.append(f"Mild fever ({temp}°F)")
        
        # Heart rate
        if heart_rate > 100:
            raw_score += self.risk_factors['rapid_heart_rate']
            reasons.append(f"Rapid heart rate ({heart_rate} bpm)")
        
        # Use ML model for final prediction
        features = np.array([[age, bp_systolic, oxygen, 
                             1 if chest_pain else 0, temp, heart_rate]])
        ml_probability = self.model.predict_proba(features)[0][1]
        
        # Combine rule-based and ML scores
        final_score = (raw_score * 0.6) + (ml_probability * 0.4)
        final_score = min(1.0, max(0.0, final_score))  # Clamp to 0-1
        
        # Determine prediction label
        if final_score >= 0.8:
            prediction = "High Risk"
        elif final_score >= 0.5:
            prediction = "Moderate Risk"
        else:
            prediction = "Low Risk"
        
        # Identify possible condition
        condition = self._identify_condition(patient_data, final_score)
        
        return {
            'risk_score': round(final_score, 2),
            'prediction': prediction,
            'reasons': reasons if reasons else ["No significant risk factors identified"],
            'condition': condition
        }
    
    def _identify_condition(self, patient_data, risk_score):
        """Identify possible medical condition based on symptoms"""
        chest_pain = patient_data.get('chest_pain', False)
        oxygen = patient_data.get('oxygen_saturation', 98)
        bp_systolic = patient_data.get('bp_systolic', 120)
        temp = patient_data.get('temperature', 98.6)
        cough = patient_data.get('cough', False)
        
        if chest_pain and oxygen < 93:
            return "Potential Cardiac Issue"
        elif chest_pain and bp_systolic > 150:
            return "Hypertensive Crisis Risk"
        elif temp > 101 and cough:
            return "Respiratory Infection"
        elif oxygen < 93:
            return "Hypoxemia Concern"
        elif bp_systolic > 150:
            return "Severe Hypertension"
        elif risk_score < 0.3:
            return "No Acute Condition Detected"
        else:
            return "General Health Monitoring Recommended"
