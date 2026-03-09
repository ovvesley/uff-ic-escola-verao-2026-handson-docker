import time
import psycopg2
from flask import Flask

app = Flask(__name__)

def get_connection():

    while True:
        try:
            conn = psycopg2.connect(
                host="db",
                database="demo_db",
                user="demo",
                password="demo"
            )
            return conn
        except:
            print("Waiting for database...")
            time.sleep(2)


@app.route("/")
def hello():

    conn = get_connection()
    cur = conn.cursor()

    cur.execute("SELECT name FROM users LIMIT 1;")
    name = cur.fetchone()[0]

    cur.close()
    conn.close()

    return f"Hello {name}! Connected to PostgreSQL 🚀"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)