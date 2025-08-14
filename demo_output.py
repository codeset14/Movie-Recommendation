"""
Demo script to show the Movie Recommendation System functionality
without running the full Streamlit app
"""

import pandas as pd
import numpy as np
import difflib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def demo_movie_recommendation():
    print("🎬 MOVIE RECOMMENDATION SYSTEM DEMO")
    print("=" * 50)
    
    # Load the data
    try:
        movies_data = pd.read_csv('movies.csv')
        print(f"✅ Dataset loaded successfully!")
        print(f"📊 Total movies: {len(movies_data):,}")
        print(f"📋 Features: {movies_data.shape[1]} columns")
        print()
        
        # Show sample movies
        print("🎭 Sample movies in the database:")
        print("-" * 30)
        sample_titles = movies_data['title'].head(10).tolist()
        for i, title in enumerate(sample_titles, 1):
            print(f"{i:2d}. {title}")
        print()
        
        # Preprocessing
        selected_features = ['genres', 'keywords', 'tagline', 'cast', 'director']
        
        # Fill missing values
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
        
        # Calculate similarity
        similarity = cosine_similarity(feature_vectors)
        
        print("🔧 Processing completed:")
        print(f"   - TF-IDF Vectorization: {feature_vectors.shape}")
        print(f"   - Similarity Matrix: {similarity.shape}")
        print()
        
        # Demo recommendation
        demo_movie = "Avatar"
        print(f"🎯 DEMO: Getting recommendations for '{demo_movie}'")
        print("-" * 40)
        
        # Get recommendations
        list_of_all_titles = movies_data['title'].tolist()
        find_close_match = difflib.get_close_matches(demo_movie, list_of_all_titles)
        
        if find_close_match:
            close_match = find_close_match[0]
            print(f"🔍 Found match: {close_match}")
            
            # Get index
            index_of_the_movie = movies_data[movies_data.title == close_match]['index'].values[0]
            
            # Get similarity scores
            similarity_score = list(enumerate(similarity[index_of_the_movie]))
            sorted_similar_movies = sorted(similarity_score, key=lambda x: x[1], reverse=True)
            
            # Show selected movie info
            movie_info = movies_data[movies_data['title'] == close_match].iloc[0]
            print(f"⭐ Rating: {movie_info['vote_average']}/10")
            print(f"🎭 Genres: {movie_info['genres']}")
            print(f"🎬 Director: {movie_info['director']}")
            print(f"📅 Release: {movie_info['release_date']}")
            print()
            
            # Show top 10 recommendations
            print("🏆 TOP 10 RECOMMENDATIONS:")
            print("=" * 50)
            
            for i, (movie_idx, score) in enumerate(sorted_similar_movies[1:11], 1):
                title = movies_data[movies_data.index == movie_idx]['title'].values[0]
                rec_info = movies_data[movies_data.index == movie_idx].iloc[0]
                similarity_pct = round(score * 100, 2)
                
                print(f"{i:2d}. {title}")
                print(f"    📊 Similarity: {similarity_pct}%")
                print(f"    ⭐ Rating: {rec_info['vote_average']}/10")
                print(f"    🎭 Genres: {rec_info['genres'][:50]}...")
                print(f"    🎬 Director: {rec_info['director']}")
                print()
        
    except FileNotFoundError:
        print("❌ Error: movies.csv file not found!")
        print("   Make sure the dataset is in the current directory.")
    except Exception as e:
        print(f"❌ Error: {str(e)}")

if __name__ == "__main__":
    demo_movie_recommendation()
