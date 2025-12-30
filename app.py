from warnings import simplefilter

import streamlit as st
import pickle
import pandas as pd
import requests

# def fetch_poster(movie_id):
#     api_key = "274526e4766dd66baf8ccbed047bed5f"
#     url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
#     response=requests.get(url)
#     data=response.json()
#     return "https://image.tmdb.org/t/p/w500/"+data['poster_path']

import time #so that we dont over run the api but this is a temp fix real fix will be to cache it
def fetch_poster(movie_id):
    api_key = "274526e4766dd66baf8ccbed047bed5f"
    url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={api_key}"
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        data = response.json()
        poster_url = "https://image.tmdb.org/t/p/w500/" + data['poster_path']
        time.sleep(0.3)  # 300ms delay - safe rate
        return poster_url
    except:
        return "https://via.placeholder.com/500x750?text=No+Poster"  # Fallback image


def recommend(movie):
    # fetching index
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    top5 = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies=[]
    recommended_movies_posters=[]

    for i in top5:
        #we are fetching this i form the code in jupyter
        movie_id=movies.iloc[i[0]].movie_id
        #fetch poster from API
        recommended_movies.append(movies.iloc[i[0]].title)
        recommended_movies_posters.append(fetch_poster(movie_id))
    return recommended_movies,recommended_movies_posters


with open('movie1_dict.pkl', 'rb') as f:
    movies_dict = pickle.load(f)
movies=pd.DataFrame(movies_dict)
similarity=pickle.load(open('similarity.pkl','rb'))

st.title("Movie Recommender System")

selected_movie_name=st.selectbox(
    'How would you like to be contacted?',
   movies['title'].values )

if st.button("Recommend"):
    names,posters=recommend(selected_movie_name)
    #using streamlit columns to display posters of movies (code copies form docs)
    col1, col2, col3 ,col4 ,col5 = st.columns(5)

    with col1:
        st.text(names[0])
        st.image(posters[0])

    with col2:
        st.text(names[1])
        st.image(posters[1])

    with col3:
        st.text(names[2])
        st.image(posters[2])

    with col4:
        st.text(names[3])
        st.image(posters[3])

    with col5:
        st.text(names[4])
        st.image(posters[4])
