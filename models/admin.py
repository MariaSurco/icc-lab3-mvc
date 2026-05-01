from dataclasses import dataclass


@dataclass
class Admin:
    id: int | None
    nombre: str
    email: str
    password_hash: str
