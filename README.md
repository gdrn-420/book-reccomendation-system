# Book Recommendation System

A simple school-project web app built with Python and Streamlit. It recommends books with similar genres and descriptions and displays each book's author.

## Files
- `app.py` — Streamlit application
- `books.csv` — sample book catalogue (edit/add books here)
- `requirements.txt` — Python packages needed

## Run on your computer
1. Install Python.
2. Open a terminal in this folder.
3. Install packages:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the app:
   ```bash
   streamlit run app.py
   ```
5. Open the local address shown in the terminal (usually http://localhost:8501).

## Publish using GitHub and Streamlit Community Cloud
1. Create a GitHub account and sign in.
2. Create a new repository, for example `book-recommendation-system`.
3. Upload `app.py`, `books.csv`, and `requirements.txt` to the repository.
4. Open Streamlit Community Cloud and sign in with GitHub.
5. Choose **Create app**, select your repository, branch (usually `main`), and main file path `app.py`.
6. Select **Deploy**. Streamlit will install packages from `requirements.txt` and publish the app.
7. Copy the app link to share it with your teacher/team.

## How it works
The app combines each book's genre and description, converts the text into TF-IDF vectors, and compares books using cosine similarity. It is a content-based recommendation demo; it does not learn from individual users' ratings or reading history.

## Add more books
Add another row to `books.csv` with these four columns: `Title`, `Author`, `Genre`, and `Description`. Keep the same column names.
