from typing import List

from config.db_connection import DBConnection
from models.question_model import Question

class QuestionDAO:
    @staticmethod
    def get_random_questions(limit: int = 10) -> List[Question]:
        conn = DBConnection.get_connection()
        if not conn:
            return []

        cursor = conn.cursor()
        cursor.execute("SELECT * FROM questions ORDER BY RANDOM() LIMIT ?", (limit,))
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        questions: List[Question] = []
        for row in rows:
            questions.append(
                Question(
                    row["question_id"],
                    row["question_text"],
                    row["option_a"],
                    row["option_b"],
                    row["option_c"],
                    row["option_d"],
                    row["correct_option"],
                )
            )
        return questions
