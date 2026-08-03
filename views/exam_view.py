import tkinter as tk
from tkinter import messagebox
from typing import TYPE_CHECKING, Callable, Dict, Optional

if TYPE_CHECKING:
    from controllers.exam_controller import ExamController

class ExamView(tk.Frame):
    def __init__(
        self,
        parent: tk.Misc,
        controller: "ExamController",
        on_submit: Callable[[], None],
    ) -> None:
        super().__init__(parent)
        self.controller: "ExamController" = controller
        self.on_submit: Callable[[], None] = on_submit
        self.selected_option: tk.StringVar = tk.StringVar()
        self.radio_buttons: Dict[str, tk.Radiobutton] = {}
        self.build_ui()
        self.update_timer()

    def build_ui(self):
        self.header_label = tk.Label(self, font=("Arial", 14, "bold"))
        self.header_label.pack(pady=10)

        self.timer_label = tk.Label(self, font=("Arial", 12, "bold"), fg="#d32f2f")
        self.timer_label.pack(pady=4)

        self.question_label = tk.Label(self, font=("Arial", 13), wraplength=530, justify="left")
        self.question_label.pack(pady=15)

        self.options_frame = tk.Frame(self)
        self.options_frame.pack(pady=10, anchor="w", padx=40)

        self.radio_buttons = {}
        for opt in ["A", "B", "C", "D"]:
            rb = tk.Radiobutton(
                self.options_frame,
                text="",
                variable=self.selected_option,
                value=opt,
                font=("Arial", 11),
                command=self.save_current_selection,
            )
            rb.pack(anchor="w", pady=5)
            self.radio_buttons[opt] = rb

        controls_frame = tk.Frame(self)
        controls_frame.pack(pady=20)

        self.flag_btn = tk.Button(controls_frame, text="Mark for Review", width=15, command=self.toggle_flag)
        self.flag_btn.grid(row=0, column=0, padx=8)

        self.prev_btn = tk.Button(controls_frame, text="Previous", command=self.prev_question, width=12)
        self.prev_btn.grid(row=0, column=1, padx=8)

        self.next_btn = tk.Button(controls_frame, text="Next", command=self.next_question, width=12)
        self.next_btn.grid(row=0, column=2, padx=8)

        self.submit_btn = tk.Button(controls_frame, text="Submit Exam", bg="#f44336", fg="white",
                                    command=self.confirm_submit, width=14)
        self.submit_btn.grid(row=0, column=3, padx=8)

    def load_question(self):
        question = self.controller.get_current_question()
        if not question:
            return

        total = len(self.controller.questions)
        idx = self.controller.current_index + 1
        self.header_label.config(text=f"Question {idx} of {total}")
        self.question_label.config(text=question.text)

        for opt, text in question.options.items():
            self.radio_buttons[opt].config(text=f"{opt}. {text}")

        saved_ans = self.controller.user_answers.get(question.question_id, "")
        self.selected_option.set(saved_ans)
        self.update_flag_button()

        self.prev_btn.config(state="normal" if idx > 1 else "disabled")
        self.next_btn.config(state="normal" if idx < total else "disabled")

    def save_current_selection(self):
        self.controller.save_answer(self.selected_option.get())

    def prev_question(self):
        if self.controller.prev_question():
            self.load_question()

    def next_question(self):
        if self.controller.next_question():
            self.load_question()

    def toggle_flag(self):
        flagged = self.controller.toggle_review_flag()
        self.update_flag_button(flagged)

    def update_flag_button(self, flagged: Optional[bool] = None) -> None:
        if flagged is None:
            flagged = self.controller.is_current_flagged()
        self.flag_btn.config(text="Flagged for Review" if flagged else "Mark for Review")

    def confirm_submit(self):
        if messagebox.askyesno("Confirm Submit", "Are you sure you want to submit the exam?"):
            self.on_submit()

    def update_timer(self):
        remaining = self.controller.decrement_timer()
        minutes = remaining // 60
        seconds = remaining % 60
        self.timer_label.config(text=f"Time Remaining: {minutes:02d}:{seconds:02d}")
        if remaining <= 0:
            messagebox.showinfo("Time Up", "Exam time is over. Your answers will be submitted automatically.")
            self.on_submit()
        else:
            self.after(1000, self.update_timer)
