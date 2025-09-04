from flask import Flask, render_template_string
import requests

app = Flask(__name__)

BACKEND_URL = "http://backend:5000/api/metrics"

@app.route("/")
def index():
    try:
        res = requests.get(BACKEND_URL).json()
        return render_template_string("<h1>Hits: {{hits}}</h1><p>Time: {{time}}</p>", hits=res["hits"], time=res["time"])
    except Exception as e:
        return f"Error connecting to backend: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=3000)
