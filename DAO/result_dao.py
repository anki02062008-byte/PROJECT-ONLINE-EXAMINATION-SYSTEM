from typing import List

from config.db_connection import DBConnection
from models.result_model import Result

class ResultDAO:
    @staticmethod
    def save_result(result_model: Result) -> bool:
        conn = DBConnection.get_connection()
        if not conn:
            return False

        cursor = conn.cursor()
        query = "INSERT INTO results (user_id, score, total_questions, taken_at) VALUES (?, ?, ?, ?)"
        cursor.execute(
            query,
            (
                result_model.user_id,
                result_model.score,
                result_model.total_questions,
                result_model.taken_at,
            ),
        )
        conn.commit()
        cursor.close()
        conn.close()
        return True

    @staticmethod
    def get_results_for_user(user_id: int) -> List[Result]:
        conn = DBConnection.get_connection()
        if not conn:
            return []

        cursor = conn.cursor()
        cursor.execute(
            "SELECT result_id, user_id, score, total_questions, taken_at "
            "FROM results WHERE user_id = ? ORDER BY taken_at DESC",
            (user_id,),
        )
        rows = cursor.fetchall()
        cursor.close()
        conn.close()

        results: List[Result] = []
        for row in rows:
            results.append(
                Result(
                    user_id=row["user_id"],
                    score=row["score"],
                    total_questions=row["total_questions"],
                    taken_at=row["taken_at"],
                    result_id=row["result_id"],
                )
            )
        return results
