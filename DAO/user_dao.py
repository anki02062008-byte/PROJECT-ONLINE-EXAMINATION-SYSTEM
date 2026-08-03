import hashlib
from typing import Optional

from config.db_connection import DBConnection
from models.user_model import User

class UserDAO:
    @staticmethod
    def _hash_password(password: str) -> str:
        return hashlib.sha256(password.encode("utf-8")).hexdigest()

    @staticmethod
    def authenticate(username: str, password: str) -> Optional[User]:
        conn = DBConnection.get_connection()
        if not conn:
            return None

        cursor = conn.cursor()
        cursor.execute("SELECT user_id, username, full_name, password_hash FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()

        if row and row["password_hash"] == UserDAO._hash_password(password):
            return User(row["user_id"], row["username"], row["full_name"])
        return None

    @staticmethod
    def get_by_username(username: str) -> Optional[User]:
        conn = DBConnection.get_connection()
        if not conn:
            return None

        cursor = conn.cursor()
        cursor.execute("SELECT user_id, username, full_name FROM users WHERE username = ?", (username,))
        row = cursor.fetchone()
        cursor.close()
        conn.close()

        if row:
            return User(row["user_id"], row["username"], row["full_name"])
        return None

    @staticmethod
    def register(username: str, password: str, full_name: str) -> bool:
        if UserDAO.get_by_username(username):
            return False

        conn = DBConnection.get_connection()
        if not conn:
            return False

        cursor = None
        try:
            cursor = conn.cursor()
            query = "INSERT INTO users (username, password_hash, full_name) VALUES (?, ?, ?)"
            cursor.execute(query, (username, UserDAO._hash_password(password), full_name))
            conn.commit()
            return True
        except Exception:
            return False
        finally:
            if cursor:
                cursor.close()
            conn.close()
