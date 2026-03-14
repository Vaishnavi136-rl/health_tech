# 🏥 SmartCare AI - Healthcare Platform

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-3.0-green.svg)](https://flask.palletsprojects.com/)
[![React](https://img.shields.io/badge/React-18-blue.svg)](https://reactjs.org/)
[![AI/ML](https://img.shields.io/badge/AI/ML-Scikit--learn-orange.svg)](https://scikit-learn.org/)

## 📋 Overview

**SmartCare AI** is an AI-powered telehealth platform that collects patient symptoms remotely, predicts health risk using machine learning, classifies urgency levels, and displays patient status on a hospital dashboard.

### ✨ Key Features

- 🤖 **AI-Powered Risk Assessment** - Rule-based + Logistic Regression model
- 🎯 **Smart Triage** - Automatic Emergency/Urgent/Routine classification  
- 📊 **Real-Time Dashboard** - Doctor interface with charts and statistics
- 🔐 **Secure Data Storage** - Encrypted patient records in SQLite database
- 💡 **Explainable AI** - Clear reasons for each prediction
- ⚡ **Instant Results** - Real-time analysis and recommendations

## 🎯 MVP Description

> "The MVP demonstrates an AI-powered telehealth system that collects patient symptoms remotely, predicts health risk using machine learning, classifies urgency levels, and displays patient status on a hospital dashboard."

## 🛠 Technology Stack

### Backend
- **Python 3.8+**
- **Flask 3.0** - Web framework
- **SQLAlchemy** - ORM for database
- **SQLite** - Database
- **Scikit-learn** - Machine Learning
- **Cryptography** - Data encryption

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **React Router** - Navigation
- **Axios** - HTTP client
- **Chart.js** - Data visualization
- **Tailwind CSS** - Styling

### AI/ML
- **Logistic Regression** - Risk prediction model
- **Rule-Based System** - Medical risk factors
- **Explainable AI** - Transparent decision-making

## 📦 Installation

### Quick Setup (Windows)

1. **Run automated setup**:
   ```cmd
   setup.bat
   ```

2. **Start backend server**:
   ```cmd
   run-backend.bat
   ```

3. **Install and start frontend** (requires Node.js):
   ```bash
   cd frontend
   npm install
   npm run dev
   ```

### Manual Setup

#### Backend

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment (Windows)
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database with sample data
python init_db.py

# Start server
python app.py
```

Backend runs on `http://localhost:5000`

#### Frontend

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend runs on `http://localhost:5173`

## 🚀 Usage

### For Patients

1. **Access Patient Portal**: Navigate to `http://localhost:5173`
2. **Register**: Enter your name and age
3. **Submit Symptoms**: Provide symptoms and vital signs
4. **Get Results**: View AI-powered risk assessment instantly

### For Doctors

1. **Login**: Click "Doctor Login" and use credentials:
   - Username: `doctor`
   - Password: `smartcare123`

2. **View Dashboard**: See all patients with:
   - Risk scores
   - Triage categories (Emergency/Urgent/Routine)
   - Vital signs
   - Recommended actions

3. **Filter Patients**: Sort by urgency level
4. **Review AI Analysis**: Understand prediction reasons

## 📊 Sample Test Case

### Input (Emergency Case)
```json
{
  "name": "John Doe",
  "age": 55,
  "symptoms": {
    "chest_pain": true,
    "shortness_of_breath": true
  },
  "vitals": {
    "bp_systolic": 160,
    "bp_diastolic": 95,
    "heart_rate": 110,
    "oxygen_saturation": 89
  }
}
```

### Expected Output
```json
{
  "risk_score": 0.91,
  "category": "Emergency",
  "color_code": "🔴",
  "action": "Call Ambulance",
  "reasons": [
    "Age > 50 (55 years)",
    "High blood pressure (160/95)",
    "Low oxygen level (89%)",
    "Chest pain reported",
    "Rapid heart rate (110 bpm)"
  ],
  "condition": "Potential Cardiac Issue"
}
```

## 🧠 AI Model Details

### Risk Factors
The AI considers multiple medical risk factors:

| Factor | Weight | Threshold |
|--------|--------|-----------|
| Age > 65 | 0.15 | Years |
| Age > 50 | 0.10 | Years |
| High BP | 0.15 | >140/90 |
| Low Oxygen | 0.20 | <93% |
| Chest Pain | 0.20 | Boolean |
| High Fever | 0.10 | >102°F |
| Rapid Heart Rate | 0.10 | >100 bpm |

### Triage Classification

| Risk Score | Category | Action |
|------------|----------|--------|
| ≥ 0.8 | 🔴 Emergency | Call Ambulance |
| 0.5 - 0.8 | 🟠 Urgent | Immediate Consultation |
| < 0.5 | 🟢 Routine | Schedule Appointment |

## 📁 Project Structure

```
HealthTech/
├── backend/
│   ├── ai_engine/           # AI risk prediction
│   │   ├── risk_calculator.py
│   │   └── triage_classifier.py
│   ├── models/              # Database models
│   │   ├── patient.py
│   │   ├── symptom.py
│   │   └── prediction.py
│   ├── routes/              # API endpoints
│   │   └── api.py
│   ├── utils/               # Utilities
│   │   └── encryption.py
│   ├── app.py               # Flask application
│   ├── config.py            # Configuration
│   ├── init_db.py           # Database initialization
│   └── requirements.txt     # Python dependencies
├── frontend/
│   ├── src/
│   │   ├── api/             # API client
│   │   ├── pages/           # React pages
│   │   │   ├── Home.jsx
│   │   │   ├── PatientRegistration.jsx
│   │   │   ├── SymptomForm.jsx
│   │   │   ├── Results.jsx
│   │   │   ├── Login.jsx
│   │   │   └── DoctorDashboard.jsx
│   │   ├── App.jsx
│   │   └── main.jsx
│   └── package.json
├── docs/
│   └── SETUP.md             # Detailed setup guide
├── setup.bat                # Windows setup script
└── run-backend.bat          # Windows run script
```

## 🔐 Security Features

- ✅ **Data Encryption** - Patient names encrypted at rest
- ✅ **Authentication** - Doctor login system
- ✅ **Input Validation** - Vitals range checking
- ✅ **CORS Protection** - Configured origins
- ✅ **SQL Injection Prevention** - SQLAlchemy ORM

⚠️ **Note**: This is an MVP. For production use, implement:
- JWT authentication
- HTTPS/TLS
- HIPAA compliance
- Role-based access control
- Audit logging

## 📈 Future Enhancements

1. **Advanced AI Model**
   - Train on real medical datasets
   - Add more conditions
   - Deep learning integration

2. **Features**
   - Telemedicine video calls
   - Prescription management
   - Appointment scheduling
   - Medical history tracking

3. **Integration**
   - Hospital EHR systems
   - Lab test results
   - Insurance verification

4. **Mobile App**
   - iOS/Android applications
   - Wearable device integration

## 🤝 Contributing

This is an educational MVP project. Contributions welcome for:
- Bug fixes
- UI/UX improvements
- Additional features
- Documentation

## 📄 License

MIT License - Educational/Research purposes

## ⚠️ Disclaimer

**This is a demonstration MVP and NOT intended for actual medical use.**

- Do NOT use for real medical diagnoses
- Do NOT replace professional medical advice
- For educational and demonstration purposes only
- Always consult qualified healthcare professionals

## 👥 Credits

Built with ❤️ for the SmartCare AI Healthcare Platform MVP

**Technologies Used:**
- Flask, React, scikit-learn, Chart.js
- And many open-source libraries

---

**Version**: 1.0.0  
**Last Updated**: March 2026  
**Status**: MVP / Prototype
