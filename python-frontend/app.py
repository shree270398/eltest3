from flask import Flask
import requests

app = Flask(__name__)

@app.route("/")
def home():
    try:
        response = requests.get("http://java-backend:8080/hello")
        return f"""
        <h1>Python Frontend</h1>
        <h2>{response.text}</h2>
        """
    except Exception:
        return "<h2>Java Backend is not running.</h2>"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
