"""
AI Recommendation System
------------------------
This project demonstrates a simple rule-based recommendation system
that suggests movies based on user preferences.

Project Features:
- Accept user interests/preferences
- Match preferences using similarity logic
- Rank recommendations by match score
- Display recommended items clearly

Concepts Demonstrated:
- Recommendation logic
- Pattern matching
- Similarity scoring
- User input handling
"""

# =========================
# MOVIE DATASET
# =========================

# Each movie contains:
# - title
# - categories/genres

movies = [
    {
        "title": "Inception",
        "genres": ["sci-fi", "action", "thriller"]
    },
    {
        "title": "Titanic",
        "genres": ["romance", "drama"]
    },
    {
        "title": "Interstellar",
        "genres": ["sci-fi", "drama", "adventure"]
    },
    {
        "title": "The Dark Knight",
        "genres": ["action", "crime", "drama"]
    },
    {
        "title": "Toy Story",
        "genres": ["animation", "family", "comedy"]
    },
    {
        "title": "Avengers: Endgame",
        "genres": ["action", "sci-fi", "adventure"]
    },
    {
        "title": "The Notebook",
        "genres": ["romance", "drama"]
    },
    {
        "title": "Finding Nemo",
        "genres": ["animation", "family", "adventure"]
    }
]

# =========================
# FUNCTION: GET USER INPUT
# =========================

def get_user_preferences():
    """
    Ask the user for movie genre preferences.

    Returns:
        list: Cleaned list of user preferences
    """

    print("\nAvailable Genres:")
    print("Action, Sci-Fi, Drama, Romance, Adventure,")
    print("Animation, Family, Comedy, Thriller, Crime")

    user_input = input(
        "\nEnter your preferred genres "
        "(separated by commas): "
    )

    # Normalize input
    preferences = [
        genre.strip().lower()
        for genre in user_input.split(",")
    ]

    return preferences


# =========================
# FUNCTION: CALCULATE SCORE
# =========================

def calculate_similarity(user_preferences, movie_genres):
    """
    Calculate similarity score based on matching genres.

    Args:
        user_preferences (list): Genres entered by user
        movie_genres (list): Genres associated with a movie

    Returns:
        int: Match score
    """

    score = 0

    for preference in user_preferences:
        if preference in movie_genres:
            score += 1

    return score


# =========================
# FUNCTION: GET RECOMMENDATIONS
# =========================

def get_recommendations(user_preferences):
    """
    Generate movie recommendations ranked by similarity score.

    Args:
        user_preferences (list): User-selected genres

    Returns:
        list: Sorted movie recommendations
    """

    recommendations = []

    for movie in movies:

        # Calculate similarity score
        score = calculate_similarity(
            user_preferences,
            movie["genres"]
        )

        # Only recommend movies with at least one match
        if score > 0:
            recommendations.append({
                "title": movie["title"],
                "genres": movie["genres"],
                "score": score
            })

    # Sort recommendations by score (highest first)
    recommendations.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return recommendations


# =========================
# FUNCTION: DISPLAY RESULTS
# =========================

def display_recommendations(recommendations):
    """
    Display recommended movies clearly.

    Args:
        recommendations (list): Ranked recommendations
    """

    print("\n========== RECOMMENDATIONS ==========\n")

    # Handle no matches
    if not recommendations:
        print("No recommendations found for those preferences.")
        return

    # Display ranked recommendations
    for index, movie in enumerate(recommendations, start=1):

        genres = ", ".join(movie["genres"])

        print(f"{index}. {movie['title']}")
        print(f"   Genres: {genres}")
        print(f"   Match Score: {movie['score']}")
        print("-" * 40)


# =========================
# MAIN PROGRAM
# =========================

def main():
    """
    Main program execution.
    """

    print("=" * 50)
    print("      AI MOVIE RECOMMENDATION SYSTEM")
    print("=" * 50)

    # Get user preferences
    user_preferences = get_user_preferences()

    # Generate recommendations
    recommendations = get_recommendations(user_preferences)

    # Display results
    display_recommendations(recommendations)

    print("\nThank you for using the recommendation system.")


# =========================
# PROGRAM ENTRY POINT
# =========================

if __name__ == "__main__":
    main()