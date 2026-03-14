import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';

function Results() {
  const navigate = useNavigate();
  const [results, setResults] = useState(null);

  useEffect(() => {
    const storedResults = sessionStorage.getItem('assessmentResults');
    if (storedResults) {
      setResults(JSON.parse(storedResults));
    } else {
      navigate('/register');
    }
  }, [navigate]);

  if (!results) {
    return null;
  }

  // Get color classes based on category
  const getColorClasses = (category) => {
    switch (category) {
      case 'Emergency':
        return 'bg-red-100 border-red-500 text-red-700';
      case 'Urgent':
        return 'bg-orange-100 border-orange-500 text-orange-700';
      default:
        return 'bg-green-100 border-green-500 text-green-700';
    }
  };

  const getRiskColor = (score) => {
    if (score >= 0.8) return 'text-red-600';
    if (score >= 0.5) return 'text-orange-600';
    return 'text-green-600';
  };

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4">
      <div className="max-w-3xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-4xl font-bold mb-2">AI Health Assessment Results</h1>
          <p className="text-gray-600">Patient: {results.patient_name}</p>
        </div>

        {/* Main Result Card */}
        <div className={`card mb-6 border-l-4 ${getColorClasses(results.category)}`}>
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-2xl font-bold">Triage Category</h2>
            <span className="text-5xl">{results.color_code}</span>
          </div>
          
          <div className="mb-4">
            <p className="text-4xl font-bold mb-2">{results.category}</p>
            <p className="text-lg">{results.action}</p>
          </div>

          <div className="pt-4 border-t">
            <div className="flex justify-between items-center">
              <span className="text-lg font-semibold">Risk Score:</span>
              <span className={`text-3xl font-bold ${getRiskColor(results.risk_score)}`}>
                {results.risk_score}
              </span>
            </div>
          </div>
        </div>

        {/* Condition Prediction */}
        <div className="card mb-6">
          <h3 className="text-xl font-semibold mb-3">Possible Condition</h3>
          <p className="text-lg text-gray-800">{results.condition}</p>
        </div>

        {/* AI Explanation */}
        <div className="card mb-6">
          <h3 className="text-xl font-semibold mb-4">AI Analysis - Risk Factors Identified</h3>
          <ul className="space-y-2">
            {results.reasons.map((reason, index) => (
              <li key={index} className="flex items-start">
                <span className="text-blue-500 mr-2">•</span>
                <span>{reason}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Important Notice */}
        {results.category === 'Emergency' && (
          <div className="bg-red-600 text-white p-6 rounded-lg mb-6 text-center animate-pulse">
            <p className="text-2xl font-bold mb-2">🚨 MEDICAL EMERGENCY 🚨</p>
            <p className="text-lg">Call emergency services immediately!</p>
          </div>
        )}

        {/* Actions */}
        <div className="grid md:grid-cols-2 gap-4">
          <button
            onClick={() => {
              sessionStorage.removeItem('currentPatientId');
              sessionStorage.removeItem('assessmentResults');
              navigate('/register');
            }}
            className="btn-secondary"
          >
            New Patient Registration
          </button>
          
          <button
            onClick={() => navigate('/')}
            className="btn-primary"
          >
            Back to Home
          </button>
        </div>
      </div>
    </div>
  );
}

export default Results;
