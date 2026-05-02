from werkzeug.security import generate_password_hash

from repositories.admin_repository import AdminRepository
from repositories.user_repository import UserRepository


class UserService:
    ADMIN_ROLE = "Administrador"
    PUBLIC_ROLES = {"Estudiante", "Docente", "Coordinador", "Invitado"}
    ADMIN_PANEL_ROLES = PUBLIC_ROLES | {ADMIN_ROLE}

    def __init__(self):
        self.repository = UserRepository()
        self.admin_repository = AdminRepository()

    def list_users(self):
        return self.repository.find_all()

    def get_user(self, user_id):
        return self.repository.find_by_id(user_id)

    def create_user(self, nombre, email, rol, password, allow_admin_role=False):
        nombre = self._clean(nombre)
        email = self._clean(email).lower()
        rol = self._clean(rol)

        if not nombre or not email or not rol or not password:
            raise ValueError("Todos los campos son obligatorios.")
        self._validate_role(rol, allow_admin_role)
        if "@" not in email:
            raise ValueError("Ingresa un email valido.")
        if len(password) < 8:
            raise ValueError("La contrasena debe tener al menos 8 caracteres.")
        if self.repository.find_by_email(email):
            raise ValueError("Ya existe un usuario registrado con ese email.")

        password_hash = generate_password_hash(password)
        user_id = self.repository.create(nombre, email, rol, password_hash)

        if rol == self.ADMIN_ROLE:
            admin_password_hash = password_hash or current_user["password_hash"]
            self.admin_repository.upsert(nombre, email, admin_password_hash)

        return user_id

    def update_user(self, user_id, nombre, email, rol, password="", allow_admin_role=False):
        nombre = self._clean(nombre)
        email = self._clean(email).lower()
        rol = self._clean(rol)
        password = password or ""

        if not nombre or not email or not rol:
            raise ValueError("Nombre, email y rol son obligatorios.")
        self._validate_role(rol, allow_admin_role)
        if "@" not in email:
            raise ValueError("Ingresa un email valido.")

        current_user = self.repository.find_by_id(user_id)
        if not current_user:
            raise ValueError("El usuario solicitado no existe.")

        existing_user = self.repository.find_by_email(email)
        if existing_user and existing_user["id"] != user_id:
            raise ValueError("Ese email ya pertenece a otro usuario.")

        password_hash = None
        if password.strip():
            if len(password) < 8:
                raise ValueError("La nueva contrasena debe tener al menos 8 caracteres.")
            password_hash = generate_password_hash(password)

        updated_rows = self.repository.update(user_id, nombre, email, rol, password_hash)
        previous_email = current_user["email"]
        previous_role = current_user["rol"]

        if previous_role == self.ADMIN_ROLE and previous_email != email:
            self.admin_repository.deactivate_by_email(previous_email)

        if rol == self.ADMIN_ROLE:
            self.admin_repository.upsert(nombre, email, password_hash)
        elif previous_role == self.ADMIN_ROLE:
            self.admin_repository.deactivate_by_email(previous_email)

        return updated_rows

    def delete_user(self, user_id):
        user = self.repository.find_by_id(user_id)
        deleted_rows = self.repository.delete(user_id)
        if user and user["rol"] == self.ADMIN_ROLE:
            self.admin_repository.deactivate_by_email(user["email"])
        return deleted_rows

    def _validate_role(self, rol, allow_admin_role):
        valid_roles = self.ADMIN_PANEL_ROLES if allow_admin_role else self.PUBLIC_ROLES
        if rol not in valid_roles:
            raise ValueError("Selecciona un rol valido.")

    @staticmethod
    def _clean(value):
        return (value or "").strip()
