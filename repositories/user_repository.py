from repositories.database import get_connection


class UserRepository:
    def find_all(self):
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                """
                SELECT id, nombre, email, rol, password_hash, created_at, updated_at
                FROM usuarios
                ORDER BY created_at DESC, id DESC
                """
            )
            return cursor.fetchall()

    def find_by_id(self, user_id):
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute(
                """
                SELECT id, nombre, email, rol, created_at, updated_at
                FROM usuarios
                WHERE id = %s
                """,
                (user_id,),
            )
            return cursor.fetchone()

    def find_by_email(self, email):
        with get_connection() as connection:
            cursor = connection.cursor(dictionary=True)
            cursor.execute("SELECT * FROM usuarios WHERE email = %s", (email,))
            return cursor.fetchone()

    def create(self, nombre, email, rol, password_hash):
        with get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                INSERT INTO usuarios (nombre, email, rol, password_hash)
                VALUES (%s, %s, %s, %s)
                """,
                (nombre, email, rol, password_hash),
            )
            connection.commit()
            return cursor.lastrowid

    def update(self, user_id, nombre, email, rol, password_hash=None):
        with get_connection() as connection:
            cursor = connection.cursor()
            if password_hash:
                cursor.execute(
                    """
                    UPDATE usuarios
                    SET nombre = %s, email = %s, rol = %s, password_hash = %s
                    WHERE id = %s
                    """,
                    (nombre, email, rol, password_hash, user_id),
                )
            else:
                cursor.execute(
                    """
                    UPDATE usuarios
                    SET nombre = %s, email = %s, rol = %s
                    WHERE id = %s
                    """,
                    (nombre, email, rol, user_id),
                )
            connection.commit()
            return cursor.rowcount

    def delete(self, user_id):
        with get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute("DELETE FROM usuarios WHERE id = %s", (user_id,))
            connection.commit()
            return cursor.rowcount
