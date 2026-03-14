import { useState } from 'react';
import { useNavigate } from 'react-router-dom';

function Login() {
  const navigate = useNavigate();
  const [credentials, setCredentials] = useState({
    username: '',
    password: ''
  });
  const [error, setError] = useState('');

  const handleChange = (e) => {
    setCredentials({
      ...credentials,
      [e.target.name]: e.target.value
    });
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    
    // Simple validation for MVP
    // In production, this would call an API endpoint
    if (credentials.username === 'doctor' && credentials.password === 'smartcare123') {
      // Store auth token
      localStorage.setItem('authToken', 'dummy-token-123');
      navigate('/dashboard');
    } else {
      setError('Invalid username or password');
    }
  };

  return (
    <div className="min-h-screen bg-gray-50 py-12 px-4">
      <div className="max-w-md mx-auto">
        {/* Back Button */}
        <button
          onClick={() => navigate('/')}
          className="mb-6 text-blue-600 hover:text-blue-800"
        >
          ← Back to Home
        </button>

        {/* Card */}
        <div className="card">
          <h1 className="text-3xl font-bold text-center mb-6">Doctor Login</h1>
          
          <form onSubmit={handleSubmit}>
            {/* Username Field */}
            <div className="mb-4">
              <label className="block text-gray-700 mb-2">Username</label>
              <input
                type="text"
                name="username"
                value={credentials.username}
                onChange={handleChange}
                className="input-field"
                placeholder="Enter username"
                required
              />
            </div>

            {/* Password Field */}
            <div className="mb-6">
              <label className="block text-gray-700 mb-2">Password</label>
              <input
                type="password"
                name="password"
                value={credentials.password}
                onChange={handleChange}
                className="input-field"
                placeholder="Enter password"
                required
              />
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
              className="btn-primary w-full"
            >
              Login to Dashboard
            </button>

            {/* Demo Credentials Hint */}
            <div className="mt-4 p-3 bg-blue-50 border border-blue-200 rounded text-sm">
              <p className="font-semibold mb-1">Demo Credentials:</p>
              <p>Username: <code className="bg-white px-2 py-1 rounded">doctor</code></p>
              <p>Password: <code className="bg-white px-2 py-1 rounded">smartcare123</code></p>
            </div>
          </form>
        </div>
      </div>
    </div>
  );
}

export default Login;
