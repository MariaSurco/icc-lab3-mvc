from dataclasses import dataclass
from datetime import datetime


@dataclass
class User:
    id: int | None
    nombre: str
    email: str
    rol: str
    password_hash: str | None = None
    created_at: datetime | None = None
