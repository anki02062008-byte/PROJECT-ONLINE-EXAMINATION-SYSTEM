# models/user_model.py
class User:
    def __init__(self, user_id: int, username: str, full_name: str) -> None:
        self.user_id: int = user_id
        self.username: str = username
        self.full_name: str = full_name