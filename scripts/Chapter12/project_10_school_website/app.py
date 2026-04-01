"""Main \texttt{\it \color{codeblue} flask} application for the school website"""

from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def home():
    """
    Display the home page.
    """
    return render_template("index.html", title="Home")

@app.route("/about/")
def about():
    """
    Display the about page.
    """
    return render_template("about.html", title="About")

@app.route("/contact/")
def contact():
    """
    Display the contact page.
    """
    return render_template("contact.html", title="Contact")

if __name__ == "__main__":
    app.run(debug=True, use_reloader=False, port=5001)
