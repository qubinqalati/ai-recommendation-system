# 🎬 AI Movie Recommendation System

> A rule-based recommendation engine that matches your genre preferences to a curated movie dataset — scored, ranked, and displayed in seconds.

---

![AI recommendation system](/images/1.png)

---

## 📌 Project Overview

This project is a **rule-based AI recommendation system** that suggests movies based on the genres you care about. You enter your preferred genres, and the system scores every movie in the dataset by how many of your preferences it matches — then ranks and displays the best results. No external APIs, no machine learning libraries; just clean logic and similarity scoring.

---

## 🎯 Goals

- Accept genre preferences from the user at runtime
- Score each movie based on how many preferences it matches
- Rank recommendations from highest to lowest match score
- Display results in a clean, readable format
- Handle edge cases like no matches gracefully

---

![AI recommendation system](/images/2.png)

---

## 📁 Project Structure

```
ai-recommendation-system/
│
└── main.py          # Full recommendation pipeline in one script
```

---

## ⚙️ How the System Works

The recommendation logic is built across four clean functions:

```
User Input  →  Similarity Scoring  →  Ranking  →  Display Results
```

| Function | Role |
|---|---|
| `get_user_preferences()` | Reads and normalises user genre input |
| `calculate_similarity()` | Scores a movie by counting genre matches |
| `get_recommendations()` | Loops the dataset, filters, and sorts by score |
| `display_recommendations()` | Prints ranked results with genre and score details |

---

## 🎬 Movie Dataset

The built-in dataset contains 8 movies spanning 10 genres:

| Movie | Genres |
|---|---|
| Inception | Sci-Fi, Action, Thriller |
| Titanic | Romance, Drama |
| Interstellar | Sci-Fi, Drama, Adventure |
| The Dark Knight | Action, Crime, Drama |
| Toy Story | Animation, Family, Comedy |
| Avengers: Endgame | Action, Sci-Fi, Adventure |
| The Notebook | Romance, Drama |
| Finding Nemo | Animation, Family, Adventure |

**Available genres:** Action, Sci-Fi, Drama, Romance, Adventure, Animation, Family, Comedy, Thriller, Crime

---

## 🚀 Getting Started

### Prerequisites

- Python 3.x

### Installation

```bash
# Clone the repository
git clone https://github.com/qubinqalati/ai-recommendation-system.git

# Navigate into the project folder
cd ai-recommendation-system
```

### Run the Program

```bash
python main.py
```

---

## 💬 Sample Interaction

```
==================================================
      AI MOVIE RECOMMENDATION SYSTEM
==================================================

Available Genres:
Action, Sci-Fi, Drama, Romance, Adventure,
Animation, Family, Comedy, Thriller, Crime

Enter your preferred genres (separated by commas): sci-fi, action, adventure

========== RECOMMENDATIONS ==========

1. Avengers: Endgame
   Genres: action, sci-fi, adventure
   Match Score: 3
----------------------------------------
2. Inception
   Genres: sci-fi, action, thriller
   Match Score: 2
----------------------------------------
3. Interstellar
   Genres: sci-fi, drama, adventure
   Match Score: 2
----------------------------------------
4. The Dark Knight
   Genres: action, crime, drama
   Match Score: 1
----------------------------------------

Thank you for using the recommendation system.
```

---

## 🧠 Similarity Scoring Explained

The core of the recommendation engine is a simple but effective scoring function:

```python
def calculate_similarity(user_preferences, movie_genres):
    score = 0
    for preference in user_preferences:
        if preference in movie_genres:
            score += 1
    return score
```

Each genre match adds 1 to the score. A movie with 3 matching genres scores higher than one with 1 match. Movies with zero matches are excluded entirely. The result is sorted in descending order so the best match always appears first.

---

## 🔑 Key Concepts Demonstrated

- **Recommendation Logic** — scoring items against user preferences to surface the most relevant results
- **Pattern Matching** — checking for genre overlap between user input and movie metadata
- **Similarity Scoring** — a lightweight but interpretable scoring method (a precursor to cosine similarity in ML)
- **Input Normalisation** — using `.strip().lower()` to handle inconsistent user input gracefully
- **Sorting with `lambda`** — ranking results by score using Python's built-in sort

---

## 🖼️ Image Ideas to Enhance This Project

Visuals that would make your README and portfolio presentation more compelling:

1. **Terminal Screenshot**
   A screenshot of the program running with a sample input and ranked output. The clearest, fastest way to communicate what the project does — always include this.

2. **Recommendation Pipeline Diagram**
   A simple flowchart: `User Input → Preference Normalisation → Similarity Scoring → Ranked Output → Display`. Build it in [draw.io](https://draw.io) or Canva. Instantly shows the architecture.

3. **Scoring Logic Illustration**
   A table-style graphic showing one movie being scored against user preferences — e.g. user enters `sci-fi, action` and you show a tick/cross grid against a movie's genres arriving at a score of 2. Great for communicating how similarity scoring works.

4. **Movie Genre Tag Cloud**
   A word cloud of all genres in the dataset, sized by how many movies share them. Can be generated in Python with the `wordcloud` library. Visually interesting and data-driven.

5. **Bar Chart: Match Scores**
   A horizontal bar chart showing all recommended movies and their match scores for a given input. Can be generated with matplotlib and saved as a PNG — turns the terminal output into a polished visual.
   ```python
   import matplotlib.pyplot as plt
   titles = [r["title"] for r in recommendations]
   scores = [r["score"] for r in recommendations]
   plt.barh(titles[::-1], scores[::-1])
   plt.xlabel("Match Score")
   plt.title("Movie Recommendations")
   plt.savefig("recommendations.png", bbox_inches="tight")
   ```

6. **"Rule-Based vs Collaborative Filtering" Diagram**
   A side-by-side comparison showing how your rule-based approach differs from ML-based recommendation systems (like Netflix uses). Demonstrates conceptual depth and shows where this project fits in the bigger picture.

7. **Styled Code Snippet**
   Paste your `calculate_similarity` function into [carbon.now.sh](https://carbon.now.sh) for a polished, shareable code image. It's the heart of the project and short enough to display cleanly.

---

## 🔮 Future Improvements

- [ ] Expand the movie dataset or load from a JSON/CSV file
- [ ] Add weighted scoring (e.g. a first-preference genre scores higher)
- [ ] Implement TF-IDF or cosine similarity for more nuanced matching
- [ ] Add a rating-based filter (e.g. only recommend movies above a threshold)
- [ ] Build a web interface using Flask or Streamlit
- [ ] Integrate with a real movie API (e.g. The Movie Database / TMDb)

---

## 📚 What I Learned

This project introduced the core ideas behind recommendation systems — how to represent preferences, measure similarity between items, and rank results meaningfully. The scoring approach used here is a simplified version of the same logic that powers real-world recommenders, making it an excellent foundation before moving into collaborative filtering and content-based ML methods.

---

## 🔗 Repository

[github.com/qubinqalati/ai-recommendation-system](https://github.com/qubinqalati/ai-recommendation-system)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

*Tell it what you love — it finds what you'll watch next. 🎬*