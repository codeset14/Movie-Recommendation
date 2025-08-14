# 🔧 Configuration Instructions

## Setting up Movie Posters (Optional)

The movie recommendation system includes beautiful movie poster images powered by The Movie Database (TMDb) API. This feature is **optional** but highly recommended for the best visual experience.

### How to Enable Movie Posters:

#### Step 1: Get a Free TMDb API Key
1. Go to [The Movie Database (TMDb)](https://www.themoviedb.org/)
2. Click "Sign Up" and create a free account
3. Verify your email address
4. Once logged in, go to your account settings
5. Click on "API" in the left sidebar
6. Click "Create" under "Request an API Key"
7. Choose "Developer" option
8. Fill out the form with your application details:
   - **Application Name**: Movie Recommendation System
   - **Application URL**: http://localhost:8501
   - **Application Summary**: Personal movie recommendation system
9. Accept the terms and submit
10. Copy your API Key (it looks like: `a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6`)

#### Step 2: Add API Key to the Application
1. Open the `movie_recommendation_app.py` file
2. Find this line near the top:
   ```python
   TMDB_API_KEY = "YOUR_API_KEY_HERE"
   ```
3. Replace `YOUR_API_KEY_HERE` with your actual API key:
   ```python
   TMDB_API_KEY = "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6"
   ```
4. Save the file

#### Step 3: Test the Configuration
1. Run the application: `streamlit run movie_recommendation_app.py`
2. Check the sidebar - it should show "✅ Movie posters enabled via TMDb API"
3. Search for a popular movie like "Avatar" or "The Dark Knight"
4. You should see movie posters in the recommendations!

### Without API Key
If you don't set up the API key, the application will still work perfectly! Instead of movie posters, you'll see placeholder images. The sidebar will show a warning with instructions on how to enable posters.

### API Key Security
- **Never share your API key publicly**
- **Don't commit it to version control** (like GitHub)
- The TMDb API has generous free limits (1000 requests per day)
- Keep your key safe and only use it for personal projects

### Troubleshooting
- **Invalid API Key**: Double-check you copied the key correctly
- **No Posters Showing**: Check your internet connection
- **Rate Limit Exceeded**: Wait a few minutes before making more requests

---

**Note**: The TMDb API is free and has generous usage limits. This integration enhances the visual appeal of your movie recommendations!
