import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Home from './pages/Home';
import PatientRegistration from './pages/PatientRegistration';
import SymptomForm from './pages/SymptomForm';
import Results from './pages/Results';
import DoctorDashboard from './pages/DoctorDashboard';
import Login from './pages/Login';

function App() {
  return (
    <Router>
      <div className="min-h-screen bg-gray-50">
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/register" element={<PatientRegistration />} />
          <Route path="/symptoms" element={<SymptomForm />} />
          <Route path="/results" element={<Results />} />
          <Route path="/dashboard" element={<DoctorDashboard />} />
          <Route path="/login" element={<Login />} />
          <Route path="*" element={<Navigate to="/" replace />} />
        </Routes>
      </div>
    </Router>
  );
}

export default App;
