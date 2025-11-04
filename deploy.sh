#!/bin/bash
# Quick deploy script for RubiBrain Dashboard

echo "🚂 RubiBrain Railway Deploy Script"
echo "=================================="

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git not found. Please install Git first:"
    echo "   • Download from: https://git-scm.com/"
    echo "   • Or use GitHub Desktop: https://desktop.github.com/"
    exit 1
fi

# Initialize git repo if not exists
if [ ! -d ".git" ]; then
    echo "📁 Initializing Git repository..."
    git init
    echo "✅ Git repository initialized"
fi

# Add all files
echo "📝 Staging all files..."
git add .

# Commit
echo "💾 Committing changes..."
git commit -m "Deploy RubiBrain Analytics Dashboard to Railway"

# Check if remote exists
if ! git remote get-url origin &> /dev/null; then
    echo "🌐 Please add your GitHub repository URL:"
    echo "   git remote add origin https://github.com/YOUR_USERNAME/rubibrain-dashboard.git"
    echo ""
    echo "🚀 Then push with:"
    echo "   git push -u origin main"
else
    echo "🚀 Pushing to GitHub..."
    git push -u origin main
    echo "✅ Code pushed to GitHub!"
fi

echo ""
echo "🎯 Next steps:"
echo "1. Go to https://railway.app"
echo "2. New Project → Deploy from GitHub"
echo "3. Select 'rubibrain-dashboard' repo"
echo "4. Set environment: DASHBOARD_PASS=your_password"
echo "5. Deploy complete! 🎉"