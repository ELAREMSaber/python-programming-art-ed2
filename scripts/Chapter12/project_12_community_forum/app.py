"""Main \texttt{\it \color{codeblue} flask} application for the community forum"""

from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    """
    Create the database table if it does not already exist.
    """
    connection = sqlite3.connect("forum.db")
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            content TEXT NOT NULL
        )
    """)

    connection.commit()
    connection.close()

def get_posts():
    """
    Retrieve all posts from the database, ordered from newest to oldest.
    """
    connection = sqlite3.connect("forum.db")
    connection.row_factory = sqlite3.Row
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM posts ORDER BY id DESC")
    posts = cursor.fetchall()

    connection.close()
    return posts

def add_post(title, content):
    """
    Insert a new post into the database.
    """
    connection = sqlite3.connect("forum.db")
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO posts (title, content) VALUES (?, ?)",
        (title, content)
    )

    connection.commit()
    connection.close()

@app.route("/", methods=["GET", "POST"])
def home():
    """
    Display all forum posts and process the submission of a new post.
    """
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        content = request.form.get("content", "").strip()

        if title and content:
            add_post(title, content)

        return redirect(url_for("home"))

    posts = get_posts()
    return render_template("home.html", posts=posts, title="Community Forum")

if __name__ == "__main__":
    init_db()
    app.run(debug=True, use_reloader=False, port=5001)
