from typing import Optional

class Result:
    def __init__(
        self,
        user_id: int,
        score: int,
        total_questions: int,
        taken_at: str,
        result_id: Optional[int] = None,
    ):
        self.result_id = result_id
        self.user_id = user_id
        self.score = score
        self.total_questions = total_questions
        self.taken_at = taken_at
