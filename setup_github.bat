@echo off
echo 🚀 Setting up GitHub Repository: Movie-Recommendation
echo.
echo This script will help you push your Movie Recommendation project to GitHub
echo.

REM Check if git is installed
git --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ❌ Git is not installed or not in PATH
    echo Please install Git from: https://git-scm.com/download/windows
    pause
    exit /b 1
)

echo ✅ Git is installed
echo.

REM Initialize git repository if not already initialized
if not exist .git (
    echo 📝 Initializing Git repository...
    git init
    git branch -M main
) else (
    echo ✅ Git repository already exists
)

echo.
echo 📋 Files that will be included in the repository:
echo.
dir /b *.py *.md *.txt *.csv *.ipynb 2>nul

echo.
echo ⚠️  IMPORTANT NOTES:
echo 1. Make sure you have created a repository named "Movie-Recommendation" on GitHub
echo 2. The movies.csv file (~23MB) will be included - this might take some time to upload
echo 3. Your TMDb API key is included in the code - consider using environment variables for production
echo.

set /p username="Enter your GitHub username: "
if "%username%"=="" (
    echo ❌ Username cannot be empty
    pause
    exit /b 1
)

echo.
echo 📦 Adding files to Git...
git add .

echo 📝 Creating initial commit...
git commit -m "Initial commit: Movie Recommendation System with Streamlit and TMDb API integration

Features:
- Content-based movie recommendation using TF-IDF and Cosine Similarity  
- Beautiful Streamlit web interface with movie posters
- TMDb API integration for real movie poster images
- Interactive search with 4,803+ movies
- Professional UI with gradient designs and responsive layout
- Comprehensive documentation and setup guides"

echo 🔗 Adding remote origin...
git remote add origin https://github.com/%username%/Movie-Recommendation.git

echo 🚀 Pushing to GitHub...
git push -u origin main

if %errorlevel% equ 0 (
    echo.
    echo 🎉 SUCCESS! Your repository has been created and pushed to GitHub!
    echo.
    echo 🔗 Repository URL: https://github.com/%username%/Movie-Recommendation
    echo 📱 You can now share this link with others!
    echo.
    echo 📋 What's included in your repository:
    echo ✅ Main Streamlit application with movie posters
    echo ✅ Complete dataset (4,803 movies)
    echo ✅ Setup and usage documentation  
    echo ✅ Requirements file for easy installation
    echo ✅ Configuration guides for TMDb API
    echo.
    echo 🎯 Next steps:
    echo 1. Visit your repository: https://github.com/%username%/Movie-Recommendation
    echo 2. Add a description and topics to your repository
    echo 3. Consider adding screenshots to your README
    echo 4. Share with friends and colleagues!
) else (
    echo.
    echo ❌ Error occurred while pushing to GitHub
    echo.
    echo 🔧 Troubleshooting steps:
    echo 1. Make sure you have created the repository "Movie-Recommendation" on GitHub
    echo 2. Check your GitHub username and password/token
    echo 3. Ensure you have push permissions to the repository
    echo.
    echo 💡 Alternative: You can also create the repository manually:
    echo 1. Go to https://github.com/new
    echo 2. Create a repository named "Movie-Recommendation"
    echo 3. Follow the instructions to push existing repository
)

echo.
pause
