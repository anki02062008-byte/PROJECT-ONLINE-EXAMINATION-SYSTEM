import tkinter as tk
from typing import TYPE_CHECKING, Callable

if TYPE_CHECKING:
    from controllers.exam_controller import ExamController

class ResultView(tk.Frame):
    def __init__(
        self,
        parent: tk.Misc,
        controller: "ExamController",
        on_restart: Callable[[], None],
    ) -> None:
        super().__init__(parent)
        self.controller: "ExamController" = controller
        self.on_restart: Callable[[], None] = on_restart
        self.build_ui()

    def build_ui(self):
        tk.Label(self, text="Exam Completed!", font=("Arial", 20, "bold"), fg="#2E7D32").pack(pady=20)
        self.score_label = tk.Label(self, font=("Arial", 16))
        self.score_label.pack(pady=10)

        self.history_frame = tk.Frame(self)
        self.history_frame.pack(pady=10)

        self.history_heading = tk.Label(self.history_frame, text="Recent Results:", font=("Arial", 12, "bold"))
        self.history_heading.pack(anchor="w")

        self.history_list = tk.Listbox(self.history_frame, width=70, height=8, font=("Arial", 11))
        self.history_list.pack(pady=6)

        action_frame = tk.Frame(self)
        action_frame.pack(pady=10)

        tk.Button(self, text="Take Exam Again", font=("Arial", 12), bg="#1976D2", fg="white",
                  command=self.on_restart, width=17).pack(pady=4)

    def display_score(self, score: int, total: int) -> None:
        percentage = (score / total) * 100 if total else 0.0
        self.score_label.config(text=f"Your Score: {score} / {total} ({percentage:.1f}%)")
        self.display_history()

    def display_history(self):
        self.history_list.delete(0, tk.END)
        history = self.controller.get_result_history()
        if not history:
            self.history_list.insert(tk.END, "No previous exam results found.")
            return

        for result in history[:10]:
            self.history_list.insert(
                tk.END,
                f"{result.taken_at} - Score: {result.score}/{result.total_questions}",
            )
