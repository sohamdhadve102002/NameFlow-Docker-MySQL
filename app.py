
from flask import Flask, render_template, request, redirect, url_for, flash
import mysql.connector
import os
import time

app = Flask(__name__)
app.secret_key = "nameflow-secret-key"

DB_CONFIG = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER", "root"),
    "password": os.getenv("DB_PASSWORD", ""),
    "database": os.getenv("DB_NAME", "nameflow_db"),
    "port": int(os.getenv("DB_PORT", "3306"))
}


def get_db():
    return mysql.connector.connect(**DB_CONFIG)


def initialize_database():
    for attempt in range(15):
        try:
            connection = get_db()
            cursor = connection.cursor()

            cursor.execute("""
                CREATE TABLE IF NOT EXISTS people (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    full_name VARCHAR(150) NOT NULL,
                    date_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            connection.commit()
            cursor.close()
            connection.close()

            print("MySQL connected successfully!")
            return

        except mysql.connector.Error as error:
            print(f"MySQL connection attempt {attempt + 1}: {error}")
            time.sleep(3)

    raise RuntimeError("MySQL connection failed")


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":

        full_name = request.form.get("full_name", "").strip()

        if not full_name or len(full_name) > 150:
            flash("Please enter a valid full name.", "error")
            return redirect(url_for("index"))

        connection = get_db()
        cursor = connection.cursor()

        cursor.execute(
            "INSERT INTO people (full_name) VALUES (%s)",
            (full_name,)
        )

        connection.commit()
        cursor.close()
        connection.close()

        flash("Name added successfully!", "success")
        return redirect(url_for("index"))

    connection = get_db()
    cursor = connection.cursor(dictionary=True)

    cursor.execute("SELECT * FROM people ORDER BY id DESC")
    people = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template("index.html", people=people)


@app.route("/edit/<int:id>", methods=["POST"])
def edit(id):

    full_name = request.form.get("full_name", "").strip()

    if not full_name or len(full_name) > 150:
        flash("Please enter a valid name.", "error")
        return redirect(url_for("index"))

    connection = get_db()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE people SET full_name=%s WHERE id=%s",
        (full_name, id)
    )

    connection.commit()
    cursor.close()
    connection.close()

    flash("Name updated successfully!", "success")
    return redirect(url_for("index"))


@app.route("/delete/<int:id>", methods=["POST"])
def delete(id):

    connection = get_db()
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM people WHERE id=%s",
        (id,)
    )

    connection.commit()
    cursor.close()
    connection.close()

    flash("Record deleted successfully!", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    initialize_database()
    app.run(host="0.0.0.0", port=5000, debug=False)
