# pyrefly: ignore [missing-import]
from flask import Flask, render_template
# pyrefly: ignore [missing-import]
import mysql.connector
from config import DB_CONFIG
import os

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(**DB_CONFIG)

@app.route('/')
def home():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM drones")
    drone_count = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM deliveries")
    delivery_count = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return render_template(
        "index.html",
        drones=drone_count,
        deliveries=delivery_count
    )

@app.route('/drones')
def drones():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM drones")
    drones_data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "drones.html",
        drones=drones_data
    )

@app.route('/deliveries')
def deliveries():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM deliveries")
    deliveries_data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "deliveries.html",
        deliveries=deliveries_data
    )

@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/monitoring')
def monitoring():

    cpu = os.getloadavg()[0]

    return render_template(
        "monitoring.html",
        cpu=cpu
    )

@app.route('/reports')
def reports():

    conn = get_db_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM drones")
    total_drones = cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM deliveries")
    total_deliveries = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM deliveries WHERE delivery_status='Delivered'"
    )
    completed = cursor.fetchone()[0]

    cursor.close()
    conn.close()

    return render_template(
        "reports.html",
        drones=total_drones,
        deliveries=total_deliveries,
        completed=completed
    )

@app.route('/pricing')
def pricing():
    return render_template("pricing.html")

if __name__ == "__main__":
    app.run(debug=True)