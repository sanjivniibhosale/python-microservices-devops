from flask import Flask, jsonify
import psycopg2
import os
from datetime import datetime

app = Flask(__name__)

DB_URL = os.getenv("DB_URL", "postgresql://postgres:postgres@database:5432/postgres")

def get_db_connection():
    conn = psycopg2.connect(DB_URL)
    return conn

@app.route("/api/metrics")
def metrics():
    conn = get_db_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO metrics (timestamp) VALUES (%s) RETURNING id;", (datetime.now(),))
    conn.commit()
    count = cur.rowcount
    cur.close()
    conn.close()
    return jsonify({"hits": count, "time": str(datetime.now())})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
