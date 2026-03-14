import { Link } from 'react-router-dom';

function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-500 to-green-400">
      <div className="container mx-auto px-4 py-16">
        {/* Header */}
        <header className="text-center text-white mb-12">
          <h1 className="text-6xl font-bold mb-4">SmartCare AI</h1>
          <p className="text-2xl">AI-Powered Healthcare Platform</p>
        </header>

        {/* Main Content */}
        <div className="grid md:grid-cols-2 gap-8 max-w-5xl mx-auto">
          {/* Patient Card */}
          <div className="card transform hover:scale-105 transition-transform">
            <div className="text-center">
              <div className="text-6xl mb-4">🏥</div>
              <h2 className="text-3xl font-bold mb-4 text-gray-800">Patient Portal</h2>
              <p className="text-gray-600 mb-6">
                Report your symptoms and get instant AI-powered health risk assessment
              </p>
              <Link to="/register" className="btn-primary inline-block">
                Start Assessment
              </Link>
            </div>
          </div>

          {/* Doctor Card */}
          <div className="card transform hover:scale-105 transition-transform">
            <div className="text-center">
              <div className="text-6xl mb-4">👨‍⚕️</div>
              <h2 className="text-3xl font-bold mb-4 text-gray-800">Doctor Dashboard</h2>
              <p className="text-gray-600 mb-6">
                View patient data, triage classifications, and priority cases
              </p>
              <Link to="/login" className="btn-primary inline-block">
                Doctor Login
              </Link>
            </div>
          </div>
        </div>

        {/* Features Section */}
        <div className="mt-16 text-white text-center">
          <h3 className="text-3xl font-bold mb-8">How It Works</h3>
          <div className="grid md:grid-cols-4 gap-6 max-w-6xl mx-auto">
            <div className="bg-white/20 backdrop-blur rounded-lg p-6">
              <div className="text-4xl mb-3">📝</div>
              <h4 className="font-bold mb-2">1. Enter Symptoms</h4>
              <p>Patient provides symptoms and vital signs</p>
            </div>
            <div className="bg-white/20 backdrop-blur rounded-lg p-6">
              <div className="text-4xl mb-3">🤖</div>
              <h4 className="font-bold mb-2">2. AI Analysis</h4>
              <p>Machine learning model assesses health risk</p>
            </div>
            <div className="bg-white/20 backdrop-blur rounded-lg p-6">
              <div className="text-4xl mb-3">🎯</div>
              <h4 className="font-bold mb-2">3. Smart Triage</h4>
              <p>Automatic classification by urgency level</p>
            </div>
            <div className="bg-white/20 backdrop-blur rounded-lg p-6">
              <div className="text-4xl mb-3">📊</div>
              <h4 className="font-bold mb-2">4. Doctor Review</h4>
              <p>Healthcare providers access prioritized list</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

export default Home;
