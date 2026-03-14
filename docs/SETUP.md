# SmartCare AI Healthcare Platform - Setup Guide

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- Node.js 16+ (optional, for frontend)
- npm (optional, for frontend)

### Backend Setup

1. **Navigate to backend directory**:
   ```bash
   cd backend
   ```

2. **Create virtual environment** (Windows):
   ```powershell
   python -m venv venv
   .\venv\Scripts\Activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize database with sample data**:
   ```bash
   python init_db.py
   ```

5. **Run Flask server**:
   ```bash
   python app.py
   ```
   
   Backend will run on `http://localhost:5000`

### Frontend Setup

1. **Navigate to frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Run development server**:
   ```bash
   npm run dev
   ```
   
   Frontend will run on `http://localhost:5173`

## 📋 API Endpoints

### Patient Management

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/api/patient/register` | POST | Register new patient |
| `/api/symptoms/submit` | POST | Submit symptoms & get AI prediction |
| `/api/patients` | GET | Get all patients |
| `/api/patient/<id>` | GET | Get specific patient details |
| `/api/dashboard/stats` | GET | Get dashboard statistics |
| `/api/health` | GET | Health check endpoint |

### Example Requests

**Register Patient**:
```json
POST /api/patient/register
{
  "name": "John Doe",
  "age": 55
}
```

**Submit Symptoms**:
```json
POST /api/symptoms/submit
{
  "patient_id": 1,
  "fever": false,
  "cough": false,
  "chest_pain": true,
  "shortness_of_breath": true,
  "fatigue": false,
  "bp_systolic": 160,
  "bp_diastolic": 95,
  "heart_rate": 110,
  "temperature": 99.2,
  "oxygen_saturation": 89
}
```

## 🔐 Security

### Default Credentials
- **Username**: `doctor`
- **Password**: `smartcare123`

⚠️ **Important**: These are demo credentials. Change them in production!

### Data Encryption
Patient data is encrypted using the `cryptography` library. The encryption key is stored in `config.py`. In production, use environment variables:

```python
ENCRYPTION_KEY = os.environ.get('ENCRYPTION_KEY')
```

## 🧪 Testing the Application

### Test Case 1: Emergency Case
Input:
- Age: 55
- BP: 160/95
- Oxygen: 89%
- Symptoms: Chest pain, Shortness of breath

Expected Output:
- Risk Score: > 0.8
- Category: Emergency 🔴
- Action: Call Ambulance

### Test Case 2: Routine Case
Input:
- Age: 28
- BP: 115/75
- Oxygen: 99%
- Symptoms: None

Expected Output:
- Risk Score: < 0.5
- Category: Routine 🟢
- Action: Schedule Appointment

## 🛠 Troubleshooting

### Backend Issues

**Port 5000 already in use**:
```bash
# Windows - Find and kill process
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

**Module not found**:
```bash
pip install -r requirements.txt --upgrade
```

### Frontend Issues

**Port 5173 already in use**:
Edit `vite.config.js` and change the port number.

**Dependencies issue**:
```bash
rm -rf node_modules package-lock.json
npm install
```

## 📊 Sample Data

The `init_db.py` script creates 6 sample patients with varying risk levels:
- 2 Emergency cases
- 2 Urgent cases  
- 2 Routine cases

This allows you to immediately test the doctor dashboard.

## 🎯 MVP Features

✅ Patient symptom input form
✅ AI-powered risk prediction (Rule-based + Logistic Regression)
✅ Smart triage classification (Emergency/Urgent/Routine)
✅ Explainable AI output (shows reasons for predictions)
✅ Secure SQLite database
✅ Doctor dashboard with visualizations
✅ Real-time statistics and charts

## 🔄 Workflow

1. Patient registers → Gets patient ID
2. Patient enters symptoms & vitals
3. AI analyzes data → Calculates risk score
4. System classifies urgency level
5. Results displayed with explanations
6. Doctor sees prioritized patient list

## 📝 Next Steps

After testing the MVP:
1. Enhance security with proper authentication (JWT)
2. Add more medical conditions to AI model
3. Integrate with real hospital systems
4. Add telemedicine video consultation
5. Implement appointment scheduling
6. Add prescription management

---

**SmartCare AI Healthcare Platform v1.0**
Built with ❤️ for better healthcare accessibility
