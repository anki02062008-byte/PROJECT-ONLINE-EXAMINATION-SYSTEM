from pathlib import Path
p = Path('models/user_model.py')
text = p.read_text(encoding='utf-8')
new = 'class User:\n    def __init__(self, user_id: int, username: str, full_name: str) -> None:\n        self.user_id: int = user_id\n        self.username: str = username\n        self.full_name: str = full_name\n'
p.write_text(new, encoding='utf-8')
print('patched user_model.py')
