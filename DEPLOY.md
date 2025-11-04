# RubiBrain Railway Deployment - Complete Setup

## 🛠️ Option 1: GitHub Desktop (Easiest)

1. Download GitHub Desktop: https://desktop.github.com/
2. Create new repo: `rubibrain-dashboard`
3. Clone to local folder
4. Copy all files from `D:\RubiBrain\rubibrain-dashboard\` into cloned folder
5. Commit & push to GitHub
6. Deploy on Railway.app

## 🛠️ Option 2: VS Code Git Integration

1. Open VS Code
2. Open folder: `D:\RubiBrain\rubibrain-dashboard\`
3. Initialize repository (Ctrl+Shift+P → "Git: Initialize Repository")
4. Stage all files (+ button in Source Control)
5. Commit with message
6. Publish to GitHub
7. Deploy on Railway.app

## 🛠️ Option 3: Portable Git

Download portable git: https://git-scm.com/download/win
Extract and use from folder without installing.

## 🚀 Railway Deploy Steps

1. Go to https://railway.app
2. Sign up/Login with GitHub
3. New Project → Deploy from GitHub repo
4. Select `rubibrain-dashboard`
5. Railway auto-detects Python & builds
6. Set environment variable: `DASHBOARD_PASS = your_password`
7. Done! Live at `https://[random-name].railway.app`

## 🔧 Test Deploy Package Locally

Your dashboard is ready at: http://localhost:5006
Password: `rubibrain2025`

Ready to ship? Pick your preferred Git option!