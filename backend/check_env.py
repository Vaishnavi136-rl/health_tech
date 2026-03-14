"""
SmartCare AI Platform - Environment Checker
Run this script to verify your Python environment is ready
"""
import sys
import subprocess

def check_python_version():
    """Check if Python version is 3.8+"""
    version = sys.version_info
    print(f"Python Version: {version.major}.{version.minor}.{version.micro}")
    
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ ERROR: Python 3.8 or higher required!")
        return False
    
    print("✅ Python version OK")
    return True

def check_packages():
    """Check if required packages are installed"""
    required_packages = [
        'flask',
        'flask_sqlalchemy',
        'flask_cors',
        'sklearn',
        'numpy',
        'cryptography'
    ]
    
    missing = []
    installed = []
    
    for package in required_packages:
        try:
            __import__(package)
            installed.append(package)
        except ImportError:
            missing.append(package)
    
    print(f"\nInstalled packages ({len(installed)}):")
    for pkg in installed:
        print(f"  ✅ {pkg}")
    
    if missing:
        print(f"\nMissing packages ({len(missing)}):")
        for pkg in missing:
            print(f"  ❌ {pkg}")
        print("\nTo install missing packages, run:")
        print("  pip install -r requirements.txt")
        return False
    
    print("\n✅ All required packages installed")
    return True

def main():
    print("=" * 60)
    print("SmartCare AI Platform - Environment Checker")
    print("=" * 60)
    print()
    
    python_ok = check_python_version()
    packages_ok = check_packages()
    
    print()
    print("=" * 60)
    
    if python_ok and packages_ok:
        print("✅ Your environment is ready!")
        print("\nNext steps:")
        print("  1. Run: python init_db.py (to initialize database)")
        print("  2. Run: python app.py (to start server)")
        print("  3. Open: http://localhost:5000")
    else:
        print("❌ Environment not ready")
        print("\nTo fix:")
        print("  1. Install Python 3.8+ if needed")
        print("  2. Run: pip install -r requirements.txt")
    
    print("=" * 60)

if __name__ == '__main__':
    main()
