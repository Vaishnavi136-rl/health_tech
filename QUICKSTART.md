# 🚀 Quick Start Guide - SmartCare AI Platform

## Option 1: If You Have Python Installed

### Fast Setup (5 minutes)

1. **Open PowerShell/Command Prompt** in the HealthTech folder

2. **Run setup script**:
   ```cmd
   setup.bat
   ```

3. **Initialize database**:
   ```cmd
   cd backend
   python init_db.py
   ```

4. **Start backend**:
   ```cmd
   python app.py
   ```
   
   ✅ Backend is running on `http://localhost:5000`

5. **Test it works**: Open browser to `http://localhost:5000/api/health`

---

## Option 2: If You DON'T Have Python Installed

### Step 1: Install Python (Windows)

1. **Download Python**:
   - Go to: https://www.python.org/downloads/
   - Download "Python 3.11" or latest version
   
2. **Install Python**:
   - Run the installer
   - ✅ CHECK: "Add Python to PATH" (IMPORTANT!)
   - Click "Install Now"

3. **Verify Installation**:
   Open PowerShell and type:
   ```powershell
   python --version
   ```
   You should see: `Python 3.11.x`

### Step 2: Setup Project

1. **Navigate to project folder**:
   ```powershell
   cd "c:\Users\Sahaja Yatelli\OneDrive\Desktop\HealthTech"
   ```

2. **Run setup**:
   ```powershell
   .\setup.bat
   ```

3. **If setup fails**, manually install dependencies:
   ```powershell
   cd backend
   python -m venv venv
   .\venv\Scripts\Activate
   pip install -r requirements.txt
   ```

### Step 3: Initialize & Run

1. **Initialize database**:
   ```powershell
   cd backend
   .\venv\Scripts\Activate
   python init_db.py
   ```

2. **Start server**:
   ```powershell
   python app.py
   ```

3. **Open browser**: `http://localhost:5000`

---

## Testing Without Frontend

You can test the backend API directly!

### Test 1: Health Check
```
GET http://localhost:5000/api/health
```

Expected response:
```json
{
  "status": "healthy",
  "message": "SmartCare API is running"
}
```

### Test 2: Get Dashboard Stats
```
GET http://localhost:5000/api/dashboard/stats
```

Expected response (with sample data):
```json
{
  "emergency_count": 2,
  "routine_count": 2,
  "total_patients": 6,
  "urgent_count": 2
}
```

### Test 3: Get All Patients
```
GET http://localhost:5000/api/patients
```

Returns list of 6 sample patients with their risk scores.

---

## Common Issues & Solutions

### Issue: "python is not recognized"

**Solution**: 
1. Install Python from https://python.org
2. During installation, check "Add Python to PATH"
3. Restart your terminal

### Issue: "ModuleNotFoundError: No module named 'flask'"

**Solution**:
```bash
cd backend
.\venv\Scripts\Activate
pip install -r requirements.txt
```

### Issue: "Port 5000 already in use"

**Solution**:
```powershell
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace PID with actual number)
taskkill /PID <PID> /F
```

### Issue: Database errors

**Solution**: Reinitialize database
```bash
cd backend
.\venv\Scripts\Activate
python init_db.py
```

---

## Frontend Setup (Optional - Requires Node.js)

If you want to run the React frontend:

### Prerequisites
- Node.js 16+ (download from https://nodejs.org)
- npm (comes with Node.js)

### Steps

1. **Install dependencies**:
   ```bash
   cd frontend
   npm install
   ```

2. **Start development server**:
   ```bash
   npm run dev
   ```

3. **Open browser**: `http://localhost:5173`

### If npm Issues

Clear cache and reinstall:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm install
```

---

## Demo Credentials

### Doctor Login
- **Username**: `doctor`
- **Password**: `smartcare123`

---

## What to Test

### Patient Workflow
1. ✅ Register a new patient
2. ✅ Enter symptoms and vitals
3. ✅ View AI assessment results
4. ✅ Check color-coded urgency

### Doctor Dashboard
1. ✅ Login with credentials
2. ✅ View all patients
3. ✅ Filter by category (Emergency/Urgent/Routine)
4. ✅ Check statistics and charts
5. ✅ Sort by risk score

### Sample Cases
Try these pre-loaded patients:
- **John Doe** - Emergency case (chest pain, low oxygen)
- **Emily Davis** - Healthy routine case
- **Michael Wilson** - Urgent respiratory issue

---

## Success Checklist

- [ ] Backend server starts without errors
- [ ] Can access `/api/health` endpoint
- [ ] Database initialized with 6 patients
- [ ] Can view patient list via API
- [ ] (Optional) Frontend loads correctly
- [ ] (Optional) Can register new patient
- [ ] (Optional) Can submit symptoms and get results
- [ ] (Optional) Doctor dashboard shows data

---

## Need Help?

### Check These Files
1. **README.md** - Full documentation
2. **docs/SETUP.md** - Detailed setup guide
3. **PROJECT_SUMMARY.md** - Implementation summary

### Environment Checker
Run this to verify your setup:
```bash
cd backend
python check_env.py
```

This will tell you what's missing!

---

## Quick Commands Reference

| Command | Purpose |
|---------|---------|
| `python --version` | Check Python version |
| `pip install -r requirements.txt` | Install dependencies |
| `python init_db.py` | Initialize database |
| `python app.py` | Start backend server |
| `npm install` | Install Node packages |
| `npm run dev` | Start frontend dev server |

---

**Ready to build something amazing! 🚀**

For detailed documentation, see [README.md](README.md)
