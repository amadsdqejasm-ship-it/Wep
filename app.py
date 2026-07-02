from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <h1>👋 Welcome to My Website</h1>
    <p>Created with Python Flask 🚀</p>
    <a href="/about">About Page</a>
    """

@app.route("/about")
def about():
    return """
    <h1>ℹ️ About Page</h1>
    <p>This is a simple website made by Python.</p>
    <a href="/">Home</a>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
