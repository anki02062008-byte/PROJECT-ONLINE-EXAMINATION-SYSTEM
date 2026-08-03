# models/question_model.py
class Question:
    def __init__(self, question_id, text, opt_a, opt_b, opt_c, opt_d, correct_opt):
        self.question_id = question_id
        self.text = text
        self.options = {
            'A': opt_a,
            'B': opt_b,
            'C': opt_c,
            'D': opt_d
        }
        self.correct_option = correct_opt