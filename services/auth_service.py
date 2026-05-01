from werkzeug.security import check_password_hash

from repositories.admin_repository import AdminRepository


class AuthService:
    def __init__(self):
        self.repository = AdminRepository()

    def authenticate(self, email, password):
        email = (email or "").strip().lower()
        password = password or ""

        if not email or not password:
            return None

        admin = self.repository.find_by_email(email)
        if admin and check_password_hash(admin["password_hash"], password):
            return admin

        return None
