# 🎬 Movie Recommendation System

A content-based movie recommendation system built with Streamlit that suggests movies based on similarity in genres, keywords, tagline, cast, and director.

## ✨ Features

- **Interactive Web Interface**: Built with Streamlit for easy usage
- **Content-Based Filtering**: Uses TF-IDF and Cosine Similarity
- **Smart Search**: Autocomplete movie search with fuzzy matching
- **Movie Posters**: Beautiful poster images from TMDb API
- **Detailed Movie Information**: View ratings, cast, director, and overview
- **Customizable Results**: Choose number of recommendations (5-30)
- **Beautiful UI**: Modern design with gradient cards and responsive layout

## 🚀 How It Works

1. **Data Processing**: Combines movie features (genres, keywords, tagline, cast, director) into a single text representation
2. **Vectorization**: Uses TF-IDF (Term Frequency-Inverse Document Frequency) to convert text to numerical vectors
3. **Similarity Calculation**: Computes cosine similarity between movie vectors
4. **Recommendation**: Returns movies with highest similarity scores to your selected movie

## 📊 Dataset

The system uses a movie dataset (`movies.csv`) containing:
- 4,803 movies
- 24 features including genres, cast, director, ratings, etc.
- Preprocessed with missing values handled

## 🛠️ Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Step 1: Clone/Download Files
Ensure you have these files in your project directory:
```
movie_recommendation_app.py
movies.csv
requirements.txt
README.md
```

### Step 2: Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 3: (Optional) Enable Movie Posters
To enable movie poster images:
1. Sign up for a free account at [The Movie Database (TMDb)](https://www.themoviedb.org/)
2. Go to [API Settings](https://www.themoviedb.org/settings/api) and request an API key
3. Open `movie_recommendation_app.py` and replace `YOUR_API_KEY_HERE` with your actual API key

**Note:** The app works perfectly without the API key, but movie posters will be replaced with placeholder images.

### Step 4: Run the Application
```bash
streamlit run movie_recommendation_app.py
```

The application will open automatically in your default web browser at `http://localhost:8501`

## 🎯 How to Use

1. **Search**: Type or select a movie from the dropdown
2. **Configure**: Choose how many recommendations you want (5-30)
3. **Get Recommendations**: Click the "Get Recommendations" button
4. **Explore**: View similar movies with similarity scores
5. **Learn More**: Check movie details in the "Movie Details" tab

## 💡 Example Usage

Try searching for:
- **Avatar** → Get sci-fi adventure recommendations
- **The Dark Knight** → Discover superhero and crime movies
- **Inception** → Find mind-bending thrillers
- **Titanic** → Explore romantic dramas

## 🔧 Technical Details

### Algorithm
- **TF-IDF Vectorization**: Converts text features to numerical vectors
- **Cosine Similarity**: Measures similarity between movie feature vectors
- **Content-Based Filtering**: Recommends based on movie content, not user behavior

### Features Used
- 🎭 **Genres**: Movie categories (Action, Comedy, Drama, etc.)
- 🏷️ **Keywords**: Descriptive tags and themes
- 📝 **Tagline**: Movie catchphrases and slogans
- 👥 **Cast**: Main actors and actresses
- 🎬 **Director**: Film director information

### Performance
- Data is cached for fast subsequent requests
- Similarity matrix precomputed for instant recommendations
- Handles fuzzy string matching for user input

## 📁 File Structure

```
📦 Movie Recommendation System
 ┣ 📜 movie_recommendation_app.py  # Main Streamlit application
 ┣ 📜 movies.csv                   # Movie dataset
 ┣ 📜 requirements.txt             # Python dependencies
 ┣ 📜 README.md                    # Documentation
 ┗ 📜 PRJ Movie Recommendation.ipynb # Original Jupyter notebook
```

## 🚨 Troubleshooting

### Common Issues:

**1. FileNotFoundError: movies.csv**
- Ensure `movies.csv` is in the same directory as the app
- Check file permissions and path

**2. Module Import Errors**
- Install required packages: `pip install -r requirements.txt`
- Check Python version compatibility

**3. App Not Loading**
- Verify Streamlit installation: `streamlit --version`
- Try running on different port: `streamlit run app.py --server.port 8502`

**4. Slow Performance**
- First run may be slower due to data preprocessing
- Subsequent runs use cached data for better performance

## 🔄 Updates & Improvements

Future enhancements could include:
- User-based collaborative filtering
- Hybrid recommendation system
- Movie poster integration
- User ratings and reviews
- Advanced filtering options
- Export recommendation lists

## 📞 Support

If you encounter any issues or have suggestions:
1. Check the troubleshooting section above
2. Ensure all dependencies are correctly installed
3. Verify that the `movies.csv` file is properly formatted

## 🏷️ Tags

`machine-learning` `recommendation-system` `streamlit` `python` `data-science` `content-based-filtering` `tfidf` `cosine-similarity` `movie-recommendations`

---

**Built with ❤️ using Streamlit and scikit-learn**
