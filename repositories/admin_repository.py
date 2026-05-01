from repositories.database import get_connection


class AdminRepository:
    def find_by_email(self, email):
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                """
                SELECT id, nombre, email, password_hash
                FROM administradores
                WHERE email = %s AND activo = TRUE
                """,
                (email,),
            )
            return cursor.fetchone()
