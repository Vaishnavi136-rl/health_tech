# 🚀 Run SmartCare AI - Step by Step

## Current Status
✅ **All code is ready!**  
❌ **Python needs to be installed**

---

## Step 1: Install Python (Required)

### Download Python
1. Go to: **https://www.python.org/downloads/**
2. Click **"Download Python 3.11"** (or latest version)
3. Save the installer

### Install Python
1. Run the downloaded installer
2. ⚠️ **IMPORTANT**: Check ✅ **"Add Python to PATH"** 
3. Click **"Install Now"**
4. Wait for installation to complete

### Verify Installation
Open PowerShell and type:
```powershell
python --version
```
You should see: `Python 3.11.x`

---

## Step 2: Setup Project (5 minutes)

### Open PowerShell in HealthTech folder
1. Navigate to: `C:\Users\Sahaja Yatelli\OneDrive\Desktop\HealthTech`
2. Right-click → "Open in Terminal" or press Shift+Right-click → "Open PowerShell window here"

### Install Dependencies
```powershell
cd backend
python -m venv venv
.\venv\Scripts\Activate
pip install -r requirements.txt
```

This will install:
- Flask (web framework)
- SQLAlchemy (database)
- scikit-learn (AI/ML)
- cryptography (security)
- And more...

Wait for installation to complete (~2-3 minutes)

---

## Step 3: Initialize Database

```powershell
python init_db.py
```

You should see:
```
✅ Sample data created successfully!
Database contains:
  - 6 patients
  - 6 symptom records
  - 6 predictions
```

---

## Step 4: Start Backend Server

```powershell
python app.py
```

You should see:
```
* Running on http://0.0.0.0:5000
* Running on http://127.0.0.1:5000
```

✅ **Backend is now running!**

---

## Step 5: Test the API

Open your browser and go to:
- **http://localhost:5000/api/health**

You should see:
```json
{
  "status": "healthy",
  "message": "SmartCare API is running"
}
```

### Test Dashboard Stats
Go to:
- **http://localhost:5000/api/dashboard/stats**

You should see the 6 sample patients loaded!

---

## Step 6: (Optional) Run Frontend

If you want the full React UI with charts and forms:

### Install Node.js (if not already installed)
1. Go to: **https://nodejs.org/**
2. Download "LTS" version
3. Install with default settings

### Setup Frontend
In a **NEW PowerShell window** (keep backend running):

```powershell
cd frontend
npm install
npm run dev
```

Frontend will start on: **http://localhost:5173**

---

## 🎯 Quick Test Commands

After installing Python, run these in order:

```powershell
# 1. Navigate to backend
cd backend

# 2. Activate virtual environment
.\venv\Scripts\Activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Initialize database
python init_db.py

# 5. Start server
python app.py
```

Then open browser to: **http://localhost:5000**

---

## 🏥 What You Can Test

### Without Frontend (Backend Only)

Test API endpoints in your browser:

1. **Health Check**: http://localhost:5000/api/health
2. **Dashboard Stats**: http://localhost:5000/api/dashboard/stats
3. **View Patients**: http://localhost:5000/api/patients
4. **Patient Details**: http://localhost:5000/api/patient/1

### With Frontend (Full UI)

Go to: **http://localhost:5173**

1. Click **"Patient Portal"** → Register patient → Enter symptoms → Get AI results
2. Click **"Doctor Login"** → Use credentials: `doctor` / `smartcare123`
3. View dashboard with all patients and charts

---

## ⚡ Fast Track (If You Have Python)

Run this single command in HealthTech folder:

```powershell
cd backend; python -m venv venv; .\venv\Scripts\Activate; pip install -r requirements.txt; python init_db.py; python app.py
```

This does everything in one go!

---

## 🐛 Troubleshooting

### "python is not recognized"
- Python not installed or not added to PATH
- Solution: Reinstall Python and check "Add to PATH"

### "ModuleNotFoundError"
- Dependencies not installed
- Solution: Run `pip install -r requirements.txt`

### "Port 5000 already in use"
- Another app using port 5000
- Solution: Close other apps or use different port in config.py

### Database errors
- Database not initialized
- Solution: Run `python init_db.py`

---

## 📋 Demo Credentials

**Doctor Dashboard Login:**
- Username: `doctor`
- Password: `smartcare123`

---

## ✅ Success Checklist

- [ ] Python 3.8+ installed
- [ ] Dependencies installed (Flask, etc.)
- [ ] Database initialized (6 patients)
- [ ] Backend server running on port 5000
- [ ] Can access /api/health in browser
- [ ] (Optional) Frontend running on port 5173

---

## 🎉 You're Ready!

Once Python is installed, follow the steps above and you'll have SmartCare AI running in under 10 minutes!

For detailed documentation, see:
- **README.md** - Full project overview
- **QUICKSTART.md** - Detailed setup guide
- **docs/SETUP.md** - Advanced configuration

---

**Need help? Check QUICKSTART.md for more detailed instructions!**
