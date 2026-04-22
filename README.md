# 🎬 Movie Recommender System

A content-based movie recommendation web app built with **Streamlit** and deployed on **Heroku**. Select any movie and instantly get 5 similar recommendations with their posters fetched from The Movie Database (TMDB) API.

## 🚀 Live Demo

Deployed on Heroku — [movie-recommender-system-rex](https://movie-recommender-system-rex.herokuapp.com)

## ✨ Features

- **Content-Based Filtering** — recommends movies based on similarity scores
- **TMDB Poster Fetching** — displays movie posters via the TMDB API
- **Interactive UI** — built with Streamlit for a clean, fast interface
- **Caching** — uses `@st.cache_data` to avoid reloading models on each request

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend / UI | Streamlit |
| Backend Logic | Python |
| Similarity Model | Cosine Similarity (precomputed) |
| Poster API | TMDB API |
| Deployment | Heroku |

## 📦 Setup & Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/NAFREX/Movie-Recommender-System-.git
cd Movie-Recommender-System-
```

### 2. Create a virtual environment
```bash
python -m venv .venv
.venv\Scripts\activate   # Windows
# or
source .venv/bin/activate  # macOS/Linux
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Add model files
The following large model files are **not included** in the repository due to GitHub's file size limits. You must generate them by running the notebook/script used to build the recommendation model:

- `similarity.pkl` — precomputed cosine similarity matrix (~184 MB)
- `movie1_dict.pkl` — processed movie metadata dictionary

### 5. Run the app
```bash
streamlit run app.py
```

## 📁 Project Structure

```
Movie-Recommender-System/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── Procfile            # Heroku process file
├── setup.sh            # Heroku setup script
├── .gitignore
└── README.md
```

## 🔑 API Key

This project uses the [TMDB API](https://www.themoviedb.org/documentation/api) to fetch movie posters.  
To use your own key, replace the `api_key` value in `app.py`.

## 📄 License

MIT License
