import streamlit as st
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

st.set_page_config(page_title="Book Recommendation System", page_icon="📚", layout="wide")

@st.cache_data
def load_books():
    books = pd.read_csv("books.csv")
    books["features"] = (
        books["Genre"].fillna("") + " " +
        books["Description"].fillna("")
    )
    return books

@st.cache_resource
def build_similarity_matrix(features):
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(features)
    return cosine_similarity(matrix)

st.title("📚 Book Recommendation System")
st.write("Choose a book you like and discover similar books.")

try:
    books = load_books()
except Exception as error:
    st.error("Could not load books.csv. Make sure it is in the same GitHub repository as app.py.")
    st.stop()

similarity = build_similarity_matrix(books["features"].tolist())

selected_book = st.selectbox("Select a book you enjoyed:", books["Title"].tolist())
number_of_recommendations = st.slider("Number of recommendations", 1, 10, 5)

if st.button("Recommend Books", type="primary"):
    selected_index = books.index[books["Title"] == selected_book][0]
    scores = list(enumerate(similarity[selected_index]))
    scores = sorted(scores, key=lambda item: item[1], reverse=True)

    recommendations = []
    for index, score in scores:
        if index != selected_index:
            recommendations.append((index, score))
        if len(recommendations) == number_of_recommendations:
            break

    st.subheader("Recommended for you")
    for rank, (index, score) in enumerate(recommendations, start=1):
        book = books.iloc[index]
        with st.container(border=True):
            st.markdown(f"### {rank}. {book['Title']}")
            st.write(f"**Author:** {book['Author']}")
            st.write(f"**Genre:** {book['Genre']}")
            st.write(book["Description"])
            st.caption(f"Similarity score: {score:.0%}")

with st.expander("View all books in the catalogue"):
    st.dataframe(books[["Title", "Author", "Genre", "Description"]], use_container_width=True)

st.caption("School project demo. Recommendations are based on similarity between book genres and descriptions.")
