import streamlit as st
import pickle
import pandas as pd
import gdown
import os

st.set_page_config(page_title="Movie Recommender", page_icon="🎬")

# Download similarity.pkl from Google Drive if not present
if not os.path.exists("similarity.pkl"):
    url = "https://drive.google.com/uc?id=1lS2Ko3kCvRv83lsiTBUJOGZWDcUj3cmC"
    gdown.download(url, "similarity.pkl", quiet=False)

# Load files
movies_dict = pickle.load(open("movies_dict.pkl", "rb"))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open("similarity.pkl", "rb"))

# Recommendation function
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x: x[1]
    )[1:6]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(movies.iloc[i[0]].title)

    return recommended_movies

# UI
st.title("🎬 Movie Recommender System")

selected_movie = st.selectbox(
    "Select a Movie",
    movies['title'].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write("✅", movie)