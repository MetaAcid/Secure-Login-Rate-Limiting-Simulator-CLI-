from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any


@dataclass(frozen=True, slots=True)
class User:
    """
    Represents an application user.

    - password_hash: derived from password + per-user salt
    - salt: per-user random salt (stored)
    - created_at: UTC ISO timestamp stored as datetime for internal use
    """
    username: str
    password_hash: str
    salt: str
    created_at: datetime

    @staticmethod
    def now_utc() -> datetime:
        return datetime.now(timezone.utc)

    def to_dict(self) -> dict[str, Any]:
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "salt": self.salt,
            "created_at": self.created_at.isoformat(),
        }

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "User":
        created_raw = data.get("created_at")
        if not isinstance(created_raw, str):
            raise ValueError("Invalid user record: created_at must be an ISO string.")

        return cls(
            username=str(data.get("username", "")),
            password_hash=str(data.get("password_hash", "")),
            salt=str(data.get("salt", "")),
            created_at=datetime.fromisoformat(created_raw),
        )