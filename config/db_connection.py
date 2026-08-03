# config/db_connection.py
import hashlib
import sqlite3
from pathlib import Path
from sqlite3 import Connection, Error
from typing import Optional

DB_FILE = Path(__file__).resolve().parents[1] / "exam.db"

class DBConnection:
    @staticmethod
    def get_connection() -> Optional[Connection]:
        try:
            connection = sqlite3.connect(DB_FILE)
            connection.row_factory = sqlite3.Row
            DBConnection.initialize_database(connection)
            return connection
        except Error as e:
            print(f"Database connection error: {e}")
            return None

    @staticmethod
    def _hash_password(password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    @staticmethod
    def initialize_database(connection: Connection) -> None:
        cursor = connection.cursor()
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                user_id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password_hash TEXT NOT NULL,
                full_name TEXT NOT NULL
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS questions (
                question_id INTEGER PRIMARY KEY AUTOINCREMENT,
                question_text TEXT NOT NULL,
                option_a TEXT NOT NULL,
                option_b TEXT NOT NULL,
                option_c TEXT NOT NULL,
                option_d TEXT NOT NULL,
                correct_option TEXT NOT NULL CHECK(correct_option IN ('A', 'B', 'C', 'D'))
            )
            """
        )
        cursor.execute(
            """
            CREATE TABLE IF NOT EXISTS results (
                result_id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                score INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                taken_at TEXT NOT NULL,
                FOREIGN KEY(user_id) REFERENCES users(user_id)
            )
            """
        )

        cursor.execute("SELECT COUNT(*) FROM users")
        if cursor.fetchone()[0] == 0:
            default_password = DBConnection._hash_password("admin123")
            cursor.execute(
                "INSERT INTO users (username, password_hash, full_name) VALUES (?, ?, ?)",
                ("admin", default_password, "Administrator"),
            )

        cursor.execute("SELECT COUNT(*) FROM questions")
        if cursor.fetchone()[0] == 0:
            sample_questions = [
                ("What is the capital of France?", "Berlin", "Madrid", "Paris", "Rome", "C"),
                ("Which language is primarily used for data science?", "C#", "Python", "HTML", "Kotlin", "B"),
                ("In which continent is Egypt located?", "Africa", "Europe", "Asia", "South America", "A"),
                ("What is 8 x 7?", "48", "54", "56", "64", "C"),
                ("Which of the following is a Python web framework?", "Django", "React", "Laravel", "Spring", "A"),
                ("What does HTML stand for?", "HyperText Markup Language", "HighText Machine Language", "Hyperloop Machine Language", "Hyperlink Text Markup Language", "A"),
                ("Which planet is known as the Red Planet?", "Venus", "Mars", "Jupiter", "Saturn", "B"),
                ("Which of these is an operating system?", "Microsoft Office", "Android", "Google Chrome", "Adobe Photoshop", "B"),
                ("In software engineering, what does MVC stand for?", "Model-View-Controller", "Minimum Viable Code", "Maximum Value Computation", "Model Version Control", "A"),
                ("What is the main purpose of a database index?", "Enforce security", "Speed up queries", "Increase disk usage", "Simplify schema design", "B"),
            ]
            cursor.executemany(
                "INSERT INTO questions (question_text, option_a, option_b, option_c, option_d, correct_option) VALUES (?, ?, ?, ?, ?, ?)",
                sample_questions,
            )

        connection.commit()
        cursor.close()
