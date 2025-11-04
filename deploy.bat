@echo off
REM Quick deploy script for Windows

echo 🚂 RubiBrain Railway Deploy Script
echo ==================================

REM Check if current directory has the required files
if not exist "app.py" (
    echo ❌ app.py not found. Make sure you're in the rubibrain-dashboard folder
    pause
    exit /b 1
)

if not exist "requirements.txt" (
    echo ❌ requirements.txt not found. Make sure you're in the rubibrain-dashboard folder
    pause
    exit /b 1
)

echo ✅ All deployment files present

REM Check if git is available
where git >nul 2>nul
if %errorlevel% neq 0 (
    echo ❌ Git not found. Please install Git first:
    echo    • Download from: https://git-scm.com/
    echo    • Or use GitHub Desktop: https://desktop.github.com/
    echo    • Or use VS Code Git integration
    pause
    exit /b 1
)

echo 📁 Git found, initializing repository...

REM Initialize git if not exists
if not exist ".git" (
    git init
    echo ✅ Git repository initialized
)

REM Add and commit files
echo 📝 Staging all files...
git add .

echo 💾 Committing changes...
git commit -m "Deploy RubiBrain Analytics Dashboard to Railway"

echo 🌐 Setup complete! Next steps:
echo 1. Create GitHub repository named 'rubibrain-dashboard'
echo 2. Run: git remote add origin https://github.com/YOUR_USERNAME/rubibrain-dashboard.git
echo 3. Run: git push -u origin main
echo 4. Go to railway.app and deploy from GitHub
echo 5. Set environment variable: DASHBOARD_PASS=your_password

pause