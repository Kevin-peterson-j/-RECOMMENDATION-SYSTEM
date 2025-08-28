# Simple Content-Based Movie Recommendation System

# Sample dataset of movies with genres
movies = [
    {"title": "The Matrix", "genres": ["Action", "Sci-Fi"]},
    {"title": "Inception", "genres": ["Action", "Sci-Fi", "Thriller"]},
    {"title": "The Godfather", "genres": ["Crime", "Drama"]},
    {"title": "Forrest Gump", "genres": ["Drama", "Romance"]},
    {"title": "Avengers: Endgame", "genres": ["Action", "Adventure", "Sci-Fi"]},
    {"title": "Titanic", "genres": ["Drama", "Romance"]},
    {"title": "The Dark Knight", "genres": ["Action", "Crime", "Drama"]},
]

# Function to recommend movies based on preferred genres
def recommend_movies(preferred_genres):
    recommendations = []
    for movie in movies:
        # Count how many preferred genres match
        match_score = len(set(preferred_genres) & set(movie["genres"]))
        if match_score > 0:
            recommendations.append((movie["title"], match_score))
    
    # Sort by match score (highest first)
    recommendations.sort(key=lambda x: x[1], reverse=True)
    
    print("\nRecommended Movies:")
    for title, score in recommendations:
        print(f"- {title} (Match Score: {score})")

# Example: Get user input for genres
print("Welcome to the Movie Recommendation System!")
user_input = input("Enter your favorite genres (comma-separated, e.g., Action,Drama): ")
preferred_genres = [genre.strip().title() for genre in user_input.split(",")]

recommend_movies(preferred_genres)
