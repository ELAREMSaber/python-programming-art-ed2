"""Main \texttt{\it \color{codeblue} flask} application for the personal portfolio"""

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    """
    Display the home page of the portfolio.
    """
    return render_template("home.html", title="Home")

@app.route("/about/")
def about():
    """
    Display the page presenting the student's profile.
    """
    return render_template("about.html", title="About")

@app.route("/projects/")
def projects():
    """
    Display the page listing the student's projects.
    """
    return render_template("projects.html", title="Projects")

@app.route("/contact/")
def contact():
    """
    Display the contact page.
    """
    return render_template("contact.html", title="Contact")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port=5001)
