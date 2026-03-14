class TriageClassifier:
    """
    Smart triage classification system
    Classifies patients into Emergency, Urgent, or Routine categories
    """
    
    @staticmethod
    def classify(risk_score):
        """
        Classify patient based on risk score
        
        Args:
            risk_score (float): Risk score between 0.0 and 1.0
            
        Returns:
            tuple: (category, color_code, action_recommended)
        """
        if risk_score >= 0.8:
            return {
                'category': 'Emergency',
                'color_code': '🔴',
                'action': 'Call Ambulance',
                'priority': 1,
                'description': 'Immediate medical attention required'
            }
        elif 0.5 <= risk_score < 0.8:
            return {
                'category': 'Urgent',
                'color_code': '🟠',
                'action': 'Immediate Consultation',
                'priority': 2,
                'description': 'Consult doctor within 24 hours'
            }
        else:
            return {
                'category': 'Routine',
                'color_code': '🟢',
                'action': 'Schedule Appointment',
                'priority': 3,
                'description': 'Schedule routine checkup'
            }
    
    @staticmethod
    def get_urgency_level(category):
        """Get numeric urgency level from category"""
        urgency_map = {
            'Emergency': 3,
            'Urgent': 2,
            'Routine': 1
        }
        return urgency_map.get(category, 0)
