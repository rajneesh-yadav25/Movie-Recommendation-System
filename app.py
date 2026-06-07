import streamlit as st
import pickle

# Load data
movies = pickle.load(open('movies.pkl', 'rb'))
import gzip

with gzip.open("similarity.pkl.gz", "rb") as f:
    similarity = pickle.load(f)

# Recommendation function
def recommend(movie):
    movie_index = movies[movies['title'] == movie].index[0]

    distances = similarity[movie_index]

    movie_list = sorted(
        list(enumerate(distances)),
        key=lambda x: x[1],
        reverse=True
    )[1:6]

    recommended_movies = []

    for i in movie_list:
        recommended_movies.append(
            movies.iloc[i[0]]['title']
        )

    return recommended_movies

# Streamlit UI
st.title("🎬 Movie Recommender System")

selected_movie_name = st.selectbox(
    "Select a Movie",
    movies['title'].values
)

if st.button("Recommend"):
    recommendations = recommend(selected_movie_name)

    st.subheader("Recommended Movies")

    for movie in recommendations:
        st.write(movie)
