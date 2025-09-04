from flask import Flask, request
from datetime import datetime

app = Flask(__name__)

@app.route("/log", methods=["POST"])
def log():
    data = request.json
    with open("logs.txt", "a") as f:
        f.write(f"{datetime.now()} - {data}\n")
    return {"status": "logged"}, 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=4000)

