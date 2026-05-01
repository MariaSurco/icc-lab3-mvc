from werkzeug.security import generate_password_hash

from repositories.user_repository import UserRepository


class UserService:
    def __init__(self):
        self.repository = UserRepository()

    def list_users(self):
        return self.repository.find_all()

    def get_user(self, user_id):
        return self.repository.find_by_id(user_id)

    def create_user(self, nombre, email, rol, password):
        nombre = self._clean(nombre)
        email = self._clean(email).lower()
        rol = self._clean(rol)

        if not nombre or not email or not rol or not password:
            raise ValueError("Todos los campos son obligatorios.")
        if "@" not in email:
            raise ValueError("Ingresa un email válido.")
        if len(password) < 8:
            raise ValueError("La contraseña debe tener al menos 8 caracteres.")
        if self.repository.find_by_email(email):
            raise ValueError("Ya existe un usuario registrado con ese email.")

        password_hash = generate_password_hash(password)
        return self.repository.create(nombre, email, rol, password_hash)

    def update_user(self, user_id, nombre, email, rol, password=""):
        nombre = self._clean(nombre)
        email = self._clean(email).lower()
        rol = self._clean(rol)
        password = password or ""

        if not nombre or not email or not rol:
            raise ValueError("Nombre, email y rol son obligatorios.")
        if "@" not in email:
            raise ValueError("Ingresa un email válido.")

        existing_user = self.repository.find_by_email(email)
        if existing_user and existing_user["id"] != user_id:
            raise ValueError("Ese email ya pertenece a otro usuario.")

        password_hash = None
        if password.strip():
            if len(password) < 8:
                raise ValueError("La nueva contraseña debe tener al menos 8 caracteres.")
            password_hash = generate_password_hash(password)

        return self.repository.update(user_id, nombre, email, rol, password_hash)

    def delete_user(self, user_id):
        return self.repository.delete(user_id)

    @staticmethod
    def _clean(value):
        return (value or "").strip()
