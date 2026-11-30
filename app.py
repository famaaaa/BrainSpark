
from flask import Flask, render_template, request
import random
import sqlite3

app = Flask(__name__)

# Connect to the database
def get_db_connection():
    connection = sqlite3.connect("brainspark.db")
    connection.row_factory = sqlite3.Row
    return connection

# Create the database table
def create_table():
    connection = get_db_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            score INTEGER NOT NULL
        )
    """)

    connection.commit()
    connection.close()


# Science question bank
questions = [
    {"question": "Which planet is known as the Red Planet?",
     "options": ["Earth", "Mars", "Venus", "Jupiter"],
     "answer": "Mars"},

    {"question": "What is the chemical symbol for water?",
     "options": ["CO2", "H2O", "O2", "NaCl"],
     "answer": "H2O"},

    {"question": "Which gas do plants absorb?",
     "options": ["Oxygen", "Carbon dioxide", "Nitrogen", "Hydrogen"],
     "answer": "Carbon dioxide"},

    {"question": "Which organ pumps blood in the human body?",
     "options": ["Brain", "Lungs", "Heart", "Kidney"],
     "answer": "Heart"},

    {"question": "How many bones are there in an adult human body?",
     "options": ["106", "206", "306", "406"],
     "answer": "206"},

    {"question": "Which is the largest planet?",
     "options": ["Earth", "Mars", "Jupiter", "Mercury"],
     "answer": "Jupiter"},

    {"question": "Which part of a plant absorbs water?",
     "options": ["Leaf", "Flower", "Root", "Stem"],
     "answer": "Root"},

    {"question": "What is the boiling point of water?",
     "options": ["50°C", "100°C", "150°C", "200°C"],
     "answer": "100°C"},

    {"question": "Which is the nearest star to Earth?",
     "options": ["Sirius", "Sun", "Polaris", "Vega"],
     "answer": "Sun"},

    {"question": "Which vitamin do we get from sunlight?",
     "options": ["Vitamin A", "Vitamin B", "Vitamin C", "Vitamin D"],
     "answer": "Vitamin D"},

    {"question": "What is the hardest natural substance?",
     "options": ["Gold", "Iron", "Diamond", "Silver"],
     "answer": "Diamond"},

    {"question": "Which animal is known as the ship of the desert?",
     "options": ["Horse", "Camel", "Elephant", "Lion"],
     "answer": "Camel"},

    {"question": "How many colours are in a rainbow?",
     "options": ["5", "6", "7", "8"],
     "answer": "7"},

    {"question": "Which planet has rings around it?",
     "options": ["Saturn", "Earth", "Mars", "Mercury"],
     "answer": "Saturn"},

    {"question": "Which is the largest ocean?",
     "options": ["Atlantic", "Indian", "Arctic", "Pacific"],
     "answer": "Pacific"},

    {"question": "What is the center of an atom called?",
     "options": ["Electron", "Nucleus", "Proton", "Shell"],
     "answer": "Nucleus"},

    {"question": "Which blood cells help fight infection?",
     "options": ["Red blood cells", "White blood cells", "Platelets", "Plasma"],
     "answer": "White blood cells"},

    {"question": "Which instrument measures temperature?",
     "options": ["Barometer", "Thermometer", "Compass", "Microscope"],
     "answer": "Thermometer"},

    {"question": "Which gas do humans need to breathe?",
     "options": ["Oxygen", "Carbon dioxide", "Helium", "Nitrogen"],
     "answer": "Oxygen"},

    {"question": "What is the natural satellite of Earth?",
     "options": ["Sun", "Mars", "Moon", "Venus"],
     "answer": "Moon"}
]


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/quiz", methods=["POST"])
def quiz():
    name = request.form.get("name", "").strip()

    if not name:
        return render_template("index.html")

    selected_questions = random.sample(questions, 5)

    return render_template(
        "quiz.html",
        name=name,
        questions=selected_questions
    )


@app.route("/result", methods=["POST"])
def result():
    name = request.form.get("name", "Student")
    score = 0

    for i in range(5):
        selected = request.form.get(f"question{i}")

        if selected == request.form.get(f"answer{i}"):
            score += 10

    if score == 50:
        badge = "Science Champion 🏆"
    elif score >= 30:
        badge = "Smart Explorer 🥇"
    elif score >= 10:
        badge = "Curious Learner ⭐"
    else:
        badge = "Beginner 🌱"

    # Save student score in database
    connection = get_db_connection()

    connection.execute(
        "INSERT INTO students (name, score) VALUES (?, ?)",
        (name, score)
    )

    connection.commit()
    connection.close()

    return render_template(
        "result.html",
        name=name,
        score=score,
        badge=badge
    )


@app.route("/leaderboard")
def leaderboard():
    connection = get_db_connection()

    students = connection.execute(
        "SELECT name, score FROM students ORDER BY score DESC"
    ).fetchall()

    connection.close()

    return render_template(
        "leaderboard.html",
        students=students
    )


if __name__ == "__main__":
    create_table()
    app.run(debug=True)
