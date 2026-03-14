import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';
import { Chart as ChartJS, ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title } from 'chart.js';
import { Pie, Bar } from 'react-chartjs-2';

ChartJS.register(ArcElement, Tooltip, Legend, CategoryScale, LinearScale, BarElement, Title);

function DoctorDashboard() {
  const navigate = useNavigate();
  const [patients, setPatients] = useState([]);
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState('all');

  useEffect(() => {
    fetchData();
  }, []);

  const fetchData = async () => {
    try {
      setLoading(true);
      const [patientsRes, statsRes] = await Promise.all([
        api.get('/patients'),
        api.get('/dashboard/stats')
      ]);
      
      setPatients(patientsRes.data);
      setStats(statsRes.data);
    } catch (err) {
      setError('Failed to load dashboard data');
    } finally {
      setLoading(false);
    }
  };

  const handleLogout = () => {
    localStorage.removeItem('authToken');
    navigate('/login');
  };

  // Filter patients
  const filteredPatients = filter === 'all' 
    ? patients 
    : patients.filter(p => p.category === filter);

  // Sort by risk score (highest first)
  const sortedPatients = [...filteredPatients].sort((a, b) => 
    (b.risk_score || 0) - (a.risk_score || 0)
  );

  // Chart data
  const pieChartData = stats ? {
    labels: ['Emergency', 'Urgent', 'Routine'],
    datasets: [
      {
        label: 'Patients',
        data: [stats.emergency_count, stats.urgent_count, stats.routine_count],
        backgroundColor: [
          'rgba(239, 68, 68, 0.7)',
          'rgba(245, 158, 11, 0.7)',
          'rgba(34, 197, 94, 0.7)'
        ],
        borderColor: [
          'rgb(239, 68, 68)',
          'rgb(245, 158, 11)',
          'rgb(34, 197, 94)'
        ],
        borderWidth: 2,
      },
    ],
  } : null;

  const barChartData = stats ? {
    labels: ['Total', 'Emergency', 'Urgent', 'Routine'],
    datasets: [
      {
        label: 'Patient Count',
        data: [
          stats.total_patients,
          stats.emergency_count,
          stats.urgent_count,
          stats.routine_count
        ],
        backgroundColor: [
          'rgba(59, 130, 246, 0.7)',
          'rgba(239, 68, 68, 0.7)',
          'rgba(245, 158, 11, 0.7)',
          'rgba(34, 197, 94, 0.7)'
        ],
        borderColor: [
          'rgb(59, 130, 246)',
          'rgb(239, 68, 68)',
          'rgb(245, 158, 11)',
          'rgb(34, 197, 94)'
        ],
        borderWidth: 2,
      },
    ],
  } : null;

  const getStatusColor = (category) => {
    switch (category) {
      case 'Emergency': return 'bg-red-100 text-red-800';
      case 'Urgent': return 'bg-orange-100 text-orange-800';
      default: return 'bg-green-100 text-green-800';
    }
  };

  if (loading) {
    return (
      <div className="min-h-screen flex items-center justify-center">
        <div className="text-xl">Loading dashboard...</div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow">
        <div className="container mx-auto px-4 py-4 flex justify-between items-center">
          <div>
            <h1 className="text-2xl font-bold text-gray-800">🏥 SmartCare Doctor Dashboard</h1>
            <p className="text-sm text-gray-600">AI-Powered Patient Triage System</p>
          </div>
          <div className="flex items-center space-x-4">
            <button onClick={handleLogout} className="btn-secondary">
              Logout
            </button>
          </div>
        </div>
      </header>

      <div className="container mx-auto px-4 py-8">
        {/* Statistics Cards */}
        {stats && (
          <div className="grid md:grid-cols-4 gap-6 mb-8">
            <div className="card bg-gradient-to-br from-blue-500 to-blue-600 text-white">
              <h3 className="text-lg font-semibold mb-2">Total Patients</h3>
              <p className="text-4xl font-bold">{stats.total_patients}</p>
            </div>
            
            <div className="card bg-gradient-to-br from-red-500 to-red-600 text-white">
              <h3 className="text-lg font-semibold mb-2">🔴 Emergency</h3>
              <p className="text-4xl font-bold">{stats.emergency_count}</p>
            </div>
            
            <div className="card bg-gradient-to-br from-orange-500 to-orange-600 text-white">
              <h3 className="text-lg font-semibold mb-2">🟠 Urgent</h3>
              <p className="text-4xl font-bold">{stats.urgent_count}</p>
            </div>
            
            <div className="card bg-gradient-to-br from-green-500 to-green-600 text-white">
              <h3 className="text-lg font-semibold mb-2">🟢 Routine</h3>
              <p className="text-4xl font-bold">{stats.routine_count}</p>
            </div>
          </div>
        )}

        {/* Charts Section */}
        <div className="grid md:grid-cols-2 gap-6 mb-8">
          <div className="card">
            <h3 className="text-xl font-semibold mb-4">Patient Distribution</h3>
            {pieChartData && <Pie data={pieChartData} />}
          </div>
          
          <div className="card">
            <h3 className="text-xl font-semibold mb-4">Triage Overview</h3>
            {barChartData && <Bar data={barChartData} options={{ responsive: true }} />}
          </div>
        </div>

        {/* Filter Controls */}
        <div className="card mb-6">
          <div className="flex flex-wrap gap-4 items-center justify-between">
            <h2 className="text-xl font-bold">Patient List</h2>
            <div className="flex gap-2">
              <button
                onClick={() => setFilter('all')}
                className={`px-4 py-2 rounded ${filter === 'all' ? 'bg-blue-600 text-white' : 'bg-gray-200'}`}
              >
                All
              </button>
              <button
                onClick={() => setFilter('Emergency')}
                className={`px-4 py-2 rounded ${filter === 'Emergency' ? 'bg-red-600 text-white' : 'bg-gray-200'}`}
              >
                Emergency
              </button>
              <button
                onClick={() => setFilter('Urgent')}
                className={`px-4 py-2 rounded ${filter === 'Urgent' ? 'bg-orange-600 text-white' : 'bg-gray-200'}`}
              >
                Urgent
              </button>
              <button
                onClick={() => setFilter('Routine')}
                className={`px-4 py-2 rounded ${filter === 'Routine' ? 'bg-green-600 text-white' : 'bg-gray-200'}`}
              >
                Routine
              </button>
            </div>
          </div>
        </div>

        {/* Patient Table */}
        <div className="card overflow-hidden">
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead className="bg-gray-100">
                <tr>
                  <th className="px-4 py-3 text-left">Patient</th>
                  <th className="px-4 py-3 text-left">Age</th>
                  <th className="px-4 py-3 text-left">Risk Score</th>
                  <th className="px-4 py-3 text-left">Status</th>
                  <th className="px-4 py-3 text-left">Action</th>
                  <th className="px-4 py-3 text-left">Vitals</th>
                </tr>
              </thead>
              <tbody>
                {sortedPatients.map((patient) => (
                  <tr 
                    key={patient.patient_id}
                    className="border-b hover:bg-gray-50"
                  >
                    <td className="px-4 py-3 font-medium">{patient.name}</td>
                    <td className="px-4 py-3">{patient.age}</td>
                    <td className="px-4 py-3">
                      <span className={`font-bold ${
                        patient.risk_score >= 0.8 ? 'text-red-600' :
                        patient.risk_score >= 0.5 ? 'text-orange-600' :
                        'text-green-600'
                      }`}>
                        {patient.risk_score || 'N/A'}
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <span className={`px-3 py-1 rounded-full text-sm font-semibold ${getStatusColor(patient.category)}`}>
                        {patient.category || 'Pending'}
                      </span>
                    </td>
                    <td className="px-4 py-3">
                      <span className="text-sm">{patient.action_recommended || '-'}</span>
                    </td>
                    <td className="px-4 py-3 text-sm text-gray-600">
                      {patient.vitals ? (
                        <div className="space-y-1">
                          <div>BP: {patient.vitals.bp}</div>
                          <div>O₂: {patient.vitals.oxygen}%</div>
                          <div>HR: {patient.vitals.heart_rate}</div>
                        </div>
                      ) : '-'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
          
          {sortedPatients.length === 0 && (
            <div className="text-center py-8 text-gray-500">
              No patients found
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default DoctorDashboard;
