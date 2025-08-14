# 🚀 GitHub Repository Setup Guide

## Step-by-Step Instructions to Push Your Movie Recommendation System to GitHub

### 📋 **Prerequisites:**
- Git installed on your computer ([Download here](https://git-scm.com/download/windows))
- GitHub account ([Create one here](https://github.com/join))
- All project files in the current directory

### 🎯 **Option 1: Automated Setup (Recommended)**

1. **Double-click** `setup_github.bat` in this folder
2. **Enter your GitHub username** when prompted
3. **Wait for the script to complete**
4. **Visit your new repository** at `https://github.com/yourusername/Movie-Recommendation`

### 🛠️ **Option 2: Manual Setup**

#### **Step 1: Create Repository on GitHub**
1. Go to [https://github.com/new](https://github.com/new)
2. **Repository name:** `Movie-Recommendation`
3. **Description:** `Content-based movie recommendation system with Streamlit and TMDb API integration`
4. **Visibility:** Public (recommended) or Private
5. **Initialize:** Leave unchecked (we have files already)
6. Click **"Create repository"**

#### **Step 2: Initialize Local Git Repository**
Open Command Prompt/PowerShell in this folder and run:

```bash
# Initialize Git repository
git init

# Set main branch
git branch -M main

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Movie Recommendation System with Streamlit and TMDb API integration

Features:
- Content-based movie recommendation using TF-IDF and Cosine Similarity  
- Beautiful Streamlit web interface with movie posters
- TMDb API integration for real movie poster images
- Interactive search with 4,803+ movies
- Professional UI with gradient designs and responsive layout
- Comprehensive documentation and setup guides"
```

#### **Step 3: Connect to GitHub and Push**
```bash
# Connect to your GitHub repository (replace 'yourusername' with your actual username)
git remote add origin https://github.com/yourusername/Movie-Recommendation.git

# Push to GitHub
git push -u origin main
```

### 📁 **Files That Will Be Uploaded:**

#### **✅ Essential Files:**
- `movie_recommendation_app.py` - Main Streamlit application
- `movies.csv` - Complete movie dataset (4,803 movies, ~23MB)
- `requirements.txt` - Python dependencies
- `README.md` - Project documentation
- `.gitignore` - Git ignore rules

#### **📚 Documentation:**
- `config_instructions.md` - TMDb API setup guide
- `STREAMLIT_OUTPUT.md` - Application interface description
- `PROJECT_SUMMARY.md` - Complete project overview
- `GITHUB_SETUP.md` - This setup guide

#### **🛠️ Additional Files:**
- `PRJ Movie Recommendation.ipynb` - Original Jupyter notebook
- `movie_rec_code.py` - Converted Python script
- `demo_output.py` - CLI demo script

### ⏱️ **Expected Upload Time:**
- **Small files:** 1-2 minutes
- **movies.csv (23MB):** 3-5 minutes depending on internet speed
- **Total:** 5-10 minutes

### 🔧 **Troubleshooting:**

#### **Authentication Issues:**
If you get authentication errors:
1. **Use Personal Access Token** instead of password:
   - Go to GitHub Settings → Developer settings → Personal access tokens
   - Generate new token with `repo` permissions
   - Use token as password when prompted

2. **Configure Git credentials:**
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your.email@example.com"
   ```

#### **Large File Warning:**
If you get warnings about the CSV file size:
- GitHub allows files up to 100MB (your CSV is ~23MB, so it's fine)
- If needed, you can exclude it by uncommenting `# movies.csv` in `.gitignore`

#### **Repository Already Exists:**
If the repository name is taken:
1. Try `Movie-Recommendation-System` or add your username
2. Update the remote URL accordingly:
   ```bash
   git remote set-url origin https://github.com/yourusername/Movie-Recommendation-System.git
   ```

### 🎉 **After Successful Upload:**

#### **Your Repository Will Include:**
✅ **Working Streamlit application** with movie posters  
✅ **Complete movie dataset** (4,803 movies)  
✅ **Professional documentation** with setup guides  
✅ **Easy installation** with requirements.txt  
✅ **TMDb API integration** for beautiful movie posters  

#### **Repository URL:**
`https://github.com/yourusername/Movie-Recommendation`

#### **Next Steps:**
1. **Add repository description** and topics on GitHub
2. **Create a release** for version management
3. **Add screenshots** to make README more attractive
4. **Share the repository** with friends and colleagues
5. **Consider deploying** to Streamlit Cloud for online access

### 📱 **Sharing Your Project:**
Once uploaded, anyone can clone and run your project:
```bash
git clone https://github.com/yourusername/Movie-Recommendation.git
cd Movie-Recommendation
pip install -r requirements.txt
streamlit run movie_recommendation_app.py
```

### 🚀 **Deploy to Streamlit Cloud (Optional):**
1. Go to [share.streamlit.io](https://share.streamlit.io)
2. Connect your GitHub repository
3. Select `movie_recommendation_app.py` as main file
4. Your app will be live at: `https://yourusername-movie-recommendation-app-streamlit-app-xyz.streamlitapp.com`

---

**🎬 Your Movie Recommendation System is now ready to share with the world! 🌟**
