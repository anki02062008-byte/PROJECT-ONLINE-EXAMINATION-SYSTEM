import tkinter as tk
from typing import Any

from controllers.exam_controller import ExamController
from views.login_view import LoginView
from views.register_view import RegisterView
from views.exam_view import ExamView
from views.result_view import ResultView

class ExamApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("MVC & DAO Online Examination System")
        self.geometry("650x520")
        self.resizable(False, False)

        self.controller = ExamController(self)
        self.current_frame: Any = None

        self.show_login()

    def switch_frame(self, frame_class: Any, *args: Any) -> None:
        if self.current_frame:
            self.current_frame.destroy()
        self.current_frame = frame_class(self, self.controller, *args)
        self.current_frame.pack(fill="both", expand=True)

    def show_login(self) -> None:
        self.switch_frame(LoginView, self.start_exam, self.show_register)

    def show_register(self):
        self.switch_frame(RegisterView, self.show_login)

    def start_exam(self) -> None:
        self.controller.start_exam()
        self.switch_frame(ExamView, self.show_result)
        self.current_frame.load_question()

    def show_result(self) -> None:
        score, total = self.controller.submit_exam()
        self.switch_frame(ResultView, self.start_exam)
        self.current_frame.display_score(score, total)

if __name__ == "__main__":
    app = ExamApp()
    app.mainloop()
