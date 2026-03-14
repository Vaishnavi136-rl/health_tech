import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';

function SymptomForm() {
  const navigate = useNavigate();
  const patientId = sessionStorage.getItem('currentPatientId');

  // Redirect if no patient ID
  if (!patientId) {
    navigate('/register');
    return null;
  }

  const [formData, setFormData] = useState({
    fever: false,
    cough: false,
    chest_pain: false,
    shortness_of_breath: false,
    fatigue: false,
    bp_systolic: '',
    bp_diastolic: '',
    heart_rate: '',
    temperature: '',
    oxygen_saturation: ''
  });

  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);

  const handleCheckboxChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.checked
    });
  };

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError('');
    setLoading(true);

    try {
      // Convert string values to numbers
      const payload = {
        patient_id: parseInt(patientId),
        fever: formData.fever,
        cough: formData.cough,
        chest_pain: formData.chest_pain,
        shortness_of_breath: formData.shortness_of_breath,
        fatigue: formData.fatigue,
        bp_systolic: parseInt(formData.bp_systolic) || 120,
        bp_diastolic: parseInt(formData.bp_diastolic) || 80,
        heart_rate: parseInt(formData.heart_rate) || 72,
        temperature: parseFloat(formData.temperature) || 98.6,
        oxygen_saturation: parseInt(formData.oxygen_saturation) || 98
      };

      const response = await api.post('/symptoms/submit', payload);
      
      // Store results in sessionStorage
      sessionStorage.setItem('assessmentResults', JSON.stringify(response.data));
      
      navigate('/results');
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to submit symptoms');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4">
      <div className="max-w-3xl mx-auto">
        {/* Back Button */}
        <button
          onClick={() => navigate('/')}
          className="mb-6 text-blue-600 hover:text-blue-800"
        >
          ← Back to Home
        </button>

        {/* Card */}
        <div className="card">
          <h1 className="text-3xl font-bold mb-2">Symptom Assessment</h1>
          <p className="text-gray-600 mb-6">Please provide your current symptoms and vital signs</p>
          
          <form onSubmit={handleSubmit}>
            {/* Symptoms Section */}
            <div className="mb-8">
              <h2 className="text-xl font-semibold mb-4">Symptoms</h2>
              <div className="grid md:grid-cols-2 gap-4">
                <label className="flex items-center space-x-3 p-4 border rounded-lg hover:bg-gray-50">
                  <input
                    type="checkbox"
                    name="fever"
                    checked={formData.fever}
                    onChange={handleCheckboxChange}
                    className="w-5 h-5"
                  />
                  <span>Fever</span>
                </label>

                <label className="flex items-center space-x-3 p-4 border rounded-lg hover:bg-gray-50">
                  <input
                    type="checkbox"
                    name="cough"
                    checked={formData.cough}
                    onChange={handleCheckboxChange}
                    className="w-5 h-5"
                  />
                  <span>Cough</span>
                </label>

                <label className="flex items-center space-x-3 p-4 border rounded-lg hover:bg-gray-50">
                  <input
                    type="checkbox"
                    name="chest_pain"
                    checked={formData.chest_pain}
                    onChange={handleCheckboxChange}
                    className="w-5 h-5"
                  />
                  <span>Chest Pain</span>
                </label>

                <label className="flex items-center space-x-3 p-4 border rounded-lg hover:bg-gray-50">
                  <input
                    type="checkbox"
                    name="shortness_of_breath"
                    checked={formData.shortness_of_breath}
                    onChange={handleCheckboxChange}
                    className="w-5 h-5"
                  />
                  <span>Shortness of Breath</span>
                </label>

                <label className="flex items-center space-x-3 p-4 border rounded-lg hover:bg-gray-50">
                  <input
                    type="checkbox"
                    name="fatigue"
                    checked={formData.fatigue}
                    onChange={handleCheckboxChange}
                    className="w-5 h-5"
                  />
                  <span>Fatigue</span>
                </label>
              </div>
            </div>

            {/* Vitals Section */}
            <div className="mb-8">
              <h2 className="text-xl font-semibold mb-4">Vital Signs</h2>
              <div className="grid md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-gray-700 mb-2">Blood Pressure - Systolic</label>
                  <input
                    type="number"
                    name="bp_systolic"
                    value={formData.bp_systolic}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="120"
                    min="60"
                    max="250"
                  />
                </div>

                <div>
                  <label className="block text-gray-700 mb-2">Blood Pressure - Diastolic</label>
                  <input
                    type="number"
                    name="bp_diastolic"
                    value={formData.bp_diastolic}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="80"
                    min="40"
                    max="150"
                  />
                </div>

                <div>
                  <label className="block text-gray-700 mb-2">Heart Rate (bpm)</label>
                  <input
                    type="number"
                    name="heart_rate"
                    value={formData.heart_rate}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="72"
                    min="40"
                    max="220"
                  />
                </div>

                <div>
                  <label className="block text-gray-700 mb-2">Temperature (°F)</label>
                  <input
                    type="number"
                    name="temperature"
                    value={formData.temperature}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="98.6"
                    step="0.1"
                    min="95"
                    max="110"
                  />
                </div>

                <div>
                  <label className="block text-gray-700 mb-2">Oxygen Saturation (%)</label>
                  <input
                    type="number"
                    name="oxygen_saturation"
                    value={formData.oxygen_saturation}
                    onChange={handleChange}
                    className="input-field"
                    placeholder="98"
                    min="70"
                    max="100"
                  />
                </div>
              </div>
            </div>

            {/* Error Message */}
            {error && (
              <div className="mb-4 p-3 bg-red-100 border border-red-400 text-red-700 rounded">
                {error}
              </div>
            )}

            {/* Submit Button */}
            <button
              type="submit"
              disabled={loading}
              className="btn-primary w-full"
            >
              {loading ? 'Analyzing...' : 'Get AI Assessment'}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}

export default SymptomForm;
