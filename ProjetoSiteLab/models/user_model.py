from database import get_db_connection

class UserModel:
    @staticmethod
    def validate_credentials(username, password):
        """Valida o utilizador executando um SELECT direto."""
        conn = get_db_connection()
        user = conn.execute(
            'SELECT * FROM users WHERE username = ? AND password = ?', 
            (username, password)
        ).fetchone()
        conn.close()
        return user is not None