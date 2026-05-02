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

    def upsert(self, nombre, email, password_hash=None):
        with get_connection() as connection:
            cursor = connection.cursor()
            if password_hash:
                cursor.execute(
                    """
                    INSERT INTO administradores (nombre, email, password_hash, activo)
                    VALUES (%s, %s, %s, TRUE)
                    ON DUPLICATE KEY UPDATE
                        nombre = VALUES(nombre),
                        password_hash = VALUES(password_hash),
                        activo = TRUE
                    """,
                    (nombre, email, password_hash),
                )
            else:
                cursor.execute(
                    """
                    UPDATE administradores
                    SET nombre = %s, activo = TRUE
                    WHERE email = %s
                    """,
                    (nombre, email),
                )
            connection.commit()
            return cursor.rowcount

    def deactivate_by_email(self, email):
        with get_connection() as connection:
            cursor = connection.cursor()
            cursor.execute(
                """
                UPDATE administradores
                SET activo = FALSE
                WHERE email = %s
                """,
                (email,),
            )
            connection.commit()
            return cursor.rowcount
