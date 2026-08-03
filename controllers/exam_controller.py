from datetime import datetime, timezone
from typing import Any, Dict, List, Optional

from DAO.user_dao import UserDAO
from DAO.question_dao import QuestionDAO
from DAO.result_dao import ResultDAO
from models.result_model import Result
from models.user_model import User

class ExamController:
    EXAM_TIME_SECONDS = 15 * 60
    EXAM_QUESTION_COUNT = 10

    def __init__(self, app_root: Any) -> None:
        self.app_root = app_root
        self.current_user: Optional[User] = None
        self.questions: List[Any] = []
        self.current_index = 0
        self.user_answers: Dict[int, str] = {}
        self.review_flags: Dict[int, bool] = {}
        self.score = 0
        self.time_remaining = self.EXAM_TIME_SECONDS

    def login(self, username: str, password: str) -> bool:
        user = UserDAO.authenticate(username, password)
        if user:
            self.current_user = user
            return True
        return False

    def register_user(self, username: str, password: str, full_name: str) -> bool:
        return UserDAO.register(username, password, full_name)

    def logout(self) -> None:
        self.current_user = None
        self.questions = []
        self.current_index = 0
        self.user_answers = {}
        self.review_flags = {}
        self.score = 0
        self.time_remaining = self.EXAM_TIME_SECONDS

    def start_exam(self) -> None:
        self.questions = QuestionDAO.get_random_questions(self.EXAM_QUESTION_COUNT)
        self.current_index = 0
        self.user_answers = {}
        self.review_flags = {}
        self.score = 0
        self.time_remaining = self.EXAM_TIME_SECONDS

    def get_current_question(self):
        if 0 <= self.current_index < len(self.questions):
            return self.questions[self.current_index]
        return None

    def save_answer(self, option_selected: str) -> None:
        question = self.get_current_question()
        if question:
            self.user_answers[question.question_id] = option_selected

    def next_question(self) -> bool:
        if self.current_index < len(self.questions) - 1:
            self.current_index += 1
            return True
        return False

    def prev_question(self) -> bool:
        if self.current_index > 0:
            self.current_index -= 1
            return True
        return False

    def toggle_review_flag(self) -> bool:
        question = self.get_current_question()
        if question is None:
            return False
        current_flag = self.review_flags.get(question.question_id, False)
        self.review_flags[question.question_id] = not current_flag
        return not current_flag

    def is_current_flagged(self) -> bool:
        question = self.get_current_question()
        if question is None:
            return False
        return self.review_flags.get(question.question_id, False)

    def decrement_timer(self) -> int:
        if self.time_remaining > 0:
            self.time_remaining -= 1
        return self.time_remaining

    def submit_exam(self):
        self.score = 0
        for q in self.questions:
            selected = self.user_answers.get(q.question_id)
            if selected == q.correct_option:
                self.score += 1

        if self.current_user:
            result = Result(
                user_id=self.current_user.user_id,
                score=self.score,
                total_questions=len(self.questions),
                taken_at=datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z"),
            )
            ResultDAO.save_result(result)

        return self.score, len(self.questions)

    def get_result_history(self) -> List[Result]:
        if not self.current_user:
            return []
        return ResultDAO.get_results_for_user(self.current_user.user_id)
