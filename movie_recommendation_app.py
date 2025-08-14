import streamlit as st
import numpy as np
import pandas as pd
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os
from pathlib import Path
import requests
from PIL import Image
import io
from urllib.parse import quote

# TMDb API Configuration
TMDB_API_KEY = "5ef3d866f010e543a99ec9bca586cd25"  # Your TMDb API key for movie posters
TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMAGE_BASE_URL = "https://image.tmdb.org/t/p/w500"

# Set page configuration
st.set_page_config(
    page_title="🎬 Movie Recommendation System",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #FF6B6B;
        text-align: center;
        margin-bottom: 2rem;
        text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
    }
    .sub-header {
        font-size: 1.5rem;
        color: #4ECDC4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .movie-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        margin: 0.5rem 0;
        border-radius: 10px;
        color: white;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .movie-title {
        font-weight: bold;
        font-size: 1.1rem;
    }
    .similarity-score {
        color: #FFE66D;
        font-weight: bold;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 10px;
        border-left: 4px solid #FF6B6B;
    }
</style>
""", unsafe_allow_html=True)

# Cache the data loading and preprocessing
@st.cache_data
def load_and_preprocess_data():
    """Load and preprocess the movie data."""
    try:
        # Try to load from current directory first
        movies_data = pd.read_csv('movies.csv')
    except FileNotFoundError:
        st.error("❌ movies.csv file not found! Please ensure the file is in the same directory as this app.")
        return None, None, None, None
    
    # Select features for recommendation
    selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']
    
    # Fill missing values with empty strings
    for feature in selected_features:
        movies_data[feature] = movies_data[feature].fillna('')
    
    # Combine features
    combined_features = (movies_data['genres'] + ' ' + 
                        movies_data['keywords'] + ' ' + 
                        movies_data['tagline'] + ' ' + 
                        movies_data['cast'] + ' ' + 
                        movies_data['director'])
    
    # Create TF-IDF vectors
    vectorizer = TfidfVectorizer()
    feature_vectors = vectorizer.fit_transform(combined_features)
    
    # Calculate cosine similarity
    similarity = cosine_similarity(feature_vectors)
    
    # Get list of all movie titles
    list_of_all_titles = movies_data['title'].tolist()
    
    return movies_data, similarity, list_of_all_titles, selected_features

@st.cache_data
def get_movie_poster(movie_title, release_year=None):
    """Fetch movie poster from TMDb API."""
    if TMDB_API_KEY == "YOUR_API_KEY_HERE":
        return None
    
    try:
        # Search for the movie
        search_url = f"{TMDB_BASE_URL}/search/movie"
        params = {
            'api_key': TMDB_API_KEY,
            'query': movie_title
        }
        
        if release_year:
            params['year'] = release_year
        
        response = requests.get(search_url, params=params)
        
        if response.status_code == 200:
            data = response.json()
            if data['results']:
                poster_path = data['results'][0]['poster_path']
                if poster_path:
                    return f"{TMDB_IMAGE_BASE_URL}{poster_path}"
        
        return None
        
    except Exception as e:
        return None

def load_image_from_url(url):
    """Load image from URL."""
    try:
        response = requests.get(url)
        if response.status_code == 200:
            return Image.open(io.BytesIO(response.content))
        return None
    except:
        return None

def get_fallback_poster():
    """Generate a fallback poster when actual poster is not available."""
    # Create a simple placeholder image
    img = Image.new('RGB', (300, 450), color='#333333')
    return img

def extract_year_from_date(date_str):
    """Extract year from date string."""
    try:
        if pd.notna(date_str) and date_str:
            return date_str.split('-')[0]
        return None
    except:
        return None

def get_movie_recommendations(movie_name, movies_data, similarity, list_of_all_titles, num_recommendations=10):
    """Get movie recommendations based on similarity."""
    try:
        # Find close matches for the movie name
        find_close_match = difflib.get_close_matches(movie_name, list_of_all_titles, n=1, cutoff=0.3)
        
        if not find_close_match:
            return None, None
        
        close_match = find_close_match[0]
        
        # Get index of the movie
        index_of_the_movie = movies_data[movies_data.title == close_match]['index'].values[0]
        
        # Get similarity scores
        similarity_score = list(enumerate(similarity[index_of_the_movie]))
        
        # Sort by similarity score (descending)
        sorted_similar_movies = sorted(similarity_score, key=lambda x: x[1], reverse=True)
        
        # Get top recommendations (excluding the movie itself)
        recommendations = []
        for i, (movie_idx, score) in enumerate(sorted_similar_movies[1:num_recommendations+1], 1):
            title = movies_data[movies_data.index == movie_idx]['title'].values[0]
            recommendations.append({
                'rank': i,
                'title': title,
                'similarity_score': round(score * 100, 2)
            })
        
        return close_match, recommendations
    
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        return None, None

def display_movie_info(movie_title, movies_data):
    """Display information about the selected movie."""
    movie_info = movies_data[movies_data['title'] == movie_title].iloc[0]
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("**🎭 Genres:**")
        st.write(movie_info['genres'])
        st.markdown("**⭐ Rating:**")
        st.write(f"{movie_info['vote_average']}/10")
        st.markdown("**🗳️ Vote Count:**")
        st.write(f"{movie_info['vote_count']:,}")
    
    with col2:
        st.markdown("**🎬 Director:**")
        st.write(movie_info['director'])
        st.markdown("**⏱️ Runtime:**")
        if pd.notna(movie_info['runtime']):
            st.write(f"{movie_info['runtime']} minutes")
        else:
            st.write("Not available")
        st.markdown("**📅 Release Date:**")
        st.write(movie_info['release_date'] if pd.notna(movie_info['release_date']) else "Not available")
    
    st.markdown("**📖 Overview:**")
    st.write(movie_info['overview'] if pd.notna(movie_info['overview']) else "No overview available")
    
    st.markdown("**🎭 Cast:**")
    st.write(movie_info['cast'][:200] + "..." if len(str(movie_info['cast'])) > 200 else movie_info['cast'])

def main():
    # Header
    st.markdown('<h1 class="main-header">🎬 Movie Recommendation System</h1>', unsafe_allow_html=True)
    st.markdown('<p class="sub-header">Discover your next favorite movie based on content similarity!</p>', unsafe_allow_html=True)
    
    # Load data
    with st.spinner("🔄 Loading movie database..."):
        movies_data, similarity, list_of_all_titles, selected_features = load_and_preprocess_data()
    
    if movies_data is None:
        return
    
    # Sidebar for information
    st.sidebar.markdown("## 📊 Dataset Information")
    st.sidebar.info(f"""
    **Total Movies:** {len(movies_data):,}
    
    **Features Used:**
    - 🎭 Genres
    - 🏷️ Keywords  
    - 📝 Tagline
    - 👥 Cast
    - 🎬 Director
    
    **Algorithm:** TF-IDF + Cosine Similarity
    """)
    
    # Sidebar for TMDb API info
    if TMDB_API_KEY == "YOUR_API_KEY_HERE":
        st.sidebar.warning("""
        ⚠️ **Movie posters disabled**
        
        To enable movie posters, get a free API key from [TMDb](https://www.themoviedb.org/settings/api) and replace `YOUR_API_KEY_HERE` in the code.
        """)
    else:
        st.sidebar.success("✅ Movie posters enabled via TMDb API")
    
    # Sidebar for instructions
    st.sidebar.markdown("## 📝 How to Use")
    st.sidebar.markdown("""
    1. **Type** a movie name in the search box
    2. **Select** from the dropdown suggestions
    3. **Choose** number of recommendations
    4. **Click** 'Get Recommendations' button
    5. **Explore** similar movies with posters!
    """)
    
    # Main interface
    st.markdown("---")
    
    # Movie input with autocomplete
    col1, col2 = st.columns([3, 1])
    
    with col1:
        movie_input = st.selectbox(
            "🔍 **Search for a movie:**",
            options=[""] + sorted(list_of_all_titles),
            index=0,
            help="Start typing to search for movies"
        )
    
    with col2:
        num_recommendations = st.slider(
            "📋 **Number of recommendations:**",
            min_value=5,
            max_value=30,
            value=10,
            step=5
        )
    
    # Get recommendations button
    if st.button("🎯 Get Recommendations", type="primary", use_container_width=True):
        if movie_input:
            with st.spinner("🔍 Finding similar movies..."):
                matched_movie, recommendations = get_movie_recommendations(
                    movie_input, movies_data, similarity, list_of_all_titles, num_recommendations
                )
            
            if matched_movie and recommendations:
                st.success(f"✅ Found recommendations for: **{matched_movie}**")
                
                # Create tabs for different views
                tab1, tab2 = st.tabs(["🎬 Recommendations", "📋 Movie Details"])
                
                with tab1:
                    st.markdown(f"### 🎯 Movies Similar to '{matched_movie}'")
                    
                    # Display recommendation for the selected movie first
                    selected_movie_info = movies_data[movies_data['title'] == matched_movie].iloc[0]
                    selected_year = extract_year_from_date(selected_movie_info['release_date'])
                    
                    st.markdown(f"#### 🎬 Selected Movie: {matched_movie}")
                    col_poster, col_info = st.columns([1, 3])
                    
                    with col_poster:
                        poster_url = get_movie_poster(matched_movie, selected_year)
                        if poster_url:
                            poster_img = load_image_from_url(poster_url)
                            if poster_img:
                                st.image(poster_img, width=200)
                            else:
                                st.image(get_fallback_poster(), width=200)
                        else:
                            st.image(get_fallback_poster(), width=200)
                    
                    with col_info:
                        st.write(f"**Rating:** {selected_movie_info['vote_average']}/10")
                        st.write(f"**Genres:** {selected_movie_info['genres']}")
                        st.write(f"**Director:** {selected_movie_info['director']}")
                        if pd.notna(selected_movie_info['overview']):
                            overview = selected_movie_info['overview']
                            st.write(f"**Overview:** {overview[:200]}..." if len(overview) > 200 else f"**Overview:** {overview}")
                    
                    st.markdown("---")
                    st.markdown("#### 🎯 Recommended Movies")
                    
                    # Display recommendations with posters
                    for i in range(0, len(recommendations), 2):
                        cols = st.columns(2)
                        
                        for j, col in enumerate(cols):
                            if i + j < len(recommendations):
                                rec = recommendations[i + j]
                                movie_info = movies_data[movies_data['title'] == rec['title']].iloc[0]
                                release_year = extract_year_from_date(movie_info['release_date'])
                                
                                with col:
                                    # Create a container for each movie
                                    with st.container():
                                        movie_col1, movie_col2 = st.columns([1, 2])
                                        
                                        with movie_col1:
                                            # Get and display poster
                                            poster_url = get_movie_poster(rec['title'], release_year)
                                            if poster_url:
                                                poster_img = load_image_from_url(poster_url)
                                                if poster_img:
                                                    st.image(poster_img, width=120)
                                                else:
                                                    st.image(get_fallback_poster(), width=120)
                                            else:
                                                st.image(get_fallback_poster(), width=120)
                                        
                                        with movie_col2:
                                            st.markdown(f"**{rec['rank']}. {rec['title']}**")
                                            st.markdown(f"⭐ {movie_info['vote_average']}/10")
                                            st.markdown(f"🎭 {movie_info['genres'][:30]}..." if len(movie_info['genres']) > 30 else f"🎭 {movie_info['genres']}")
                                            st.markdown(f"🎬 {movie_info['director']}")
                                            st.markdown(f"📊 **{rec['similarity_score']}% Similar**")
                                        
                                        st.markdown("---")
                
                with tab2:
                    st.markdown(f"### 📋 Details for '{matched_movie}'")
                    display_movie_info(matched_movie, movies_data)
                
            else:
                st.error(f"❌ Sorry, couldn't find any movie similar to '{movie_input}'. Please try a different movie name.")
        else:
            st.warning("⚠️ Please select a movie from the dropdown.")
    
    # Sample suggestions
    st.markdown("---")
    st.markdown("### 💡 Try these popular movies:")
    
    sample_movies = ["Avatar", "The Dark Knight", "Inception", "Titanic", "Avengers: Endgame", 
                     "Star Wars", "Jurassic Park", "The Matrix", "Iron Man", "Spider-Man"]
    
    # Display sample movies in columns
    cols = st.columns(5)
    for i, movie in enumerate(sample_movies):
        with cols[i % 5]:
            if st.button(movie, key=f"sample_{i}"):
                st.query_params.movie = movie
                st.rerun()
    
    # Footer
    st.markdown("---")
    st.markdown("""
    <div style='text-align: center; color: #666; padding: 1rem;'>
        <p>🎬 Built with Streamlit | 📊 Powered by scikit-learn | 🎯 Content-based Filtering</p>
    </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()
