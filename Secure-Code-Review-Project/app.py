from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

DATABASE = "users.db"

# Demo credentials for code-review practice
import os

ADMIN_USERNAME = os.getenv("ADMIN_USERNAME")
ADMIN_PASSWORD = os.getenv("ADMIN_PASSWORD")


HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Portal</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background: #f4f6f8;
            margin: 0;
            padding: 40px;
        }

        .container {
            max-width: 700px;
            margin: auto;
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }

        h1 {
            color: #17324d;
        }

        input {
            width: 100%;
            padding: 10px;
            margin: 8px 0;
            box-sizing: border-box;
        }

        button {
            padding: 10px 20px;
            background: #17324d;
            color: white;
            border: none;
            cursor: pointer;
        }

        .result {
            margin-top: 20px;
            padding: 15px;
            background: #eef4f8;
        }
    </style>
</head>

<body>

<div class="container">

    <h1>Student Portal</h1>

    <p>
        Secure Code Review Demonstration Application
    </p>

    <hr>

    <h2>Student Search</h2>

    <form method="GET" action="/search">

        <input
            type="text"
            name="name"
            placeholder="Enter student name"
        >

        <button type="submit">
            Search
        </button>

    </form>


    <h2>Admin Login</h2>

    <form method="POST" action="/login">

        <input
            type="text"
            name="username"
            placeholder="Username"
        >

        <input
            type="password"
            name="password"
            placeholder="Password"
        >

        <button type="submit">
            Login
        </button>

    </form>


    {% if message %}

        <div class="result">

            <strong>
                {{ message }}
            </strong>

        </div>

    {% endif %}

</div>

</body>
</html>
"""


def create_database():

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY,
            name TEXT,
            course TEXT
        )
    """)

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    count = cursor.fetchone()[0]

    if count == 0:

        students = [
            ("Rahul", "Computer Science"),
            ("Anita", "Information Technology"),
            ("Kiran", "Electronics")
        ]

        cursor.executemany(
            "INSERT INTO students (name, course) VALUES (?, ?)",
            students
        )

    connection.commit()

    connection.close()


@app.route("/")
def home():

    return render_template_string(
        HTML,
        message=None
    )


@app.route("/search")
def search():

    name = request.args.get("name", "")

    connection = sqlite3.connect(DATABASE)

    cursor = connection.cursor()

    # Intentionally insecure SQL construction.
    # This is included only for the local security-review exercise.

    query = (
        "SELECT name, course FROM students "
        "WHERE name = '" + name + "'"
    )

    try:

        cursor.execute(query)

        student = cursor.fetchone()

        if student:

            message = (
                "Student: "
                + student[0]
                + " | Course: "
                + student[1]
            )

        else:

            message = "Student not found."

    except Exception:

        message = "Database error."

    connection.close()

    return render_template_string(
        HTML,
        message=message
    )


@app.route("/login", methods=["POST"])
def login():

    username = request.form.get("username", "")
    password = request.form.get("password", "")

    if (
        username == ADMIN_USERNAME
        and password == ADMIN_PASSWORD
    ):

        return render_template_string(
            HTML,
            message="Login successful."
        )

    return render_template_string(
        HTML,
        message="Invalid username or password."
    )


if __name__ == "__main__":

    create_database()

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )