from __future__ import annotations

import re


_USERNAME_RE = re.compile(r"^[a-zA-Z0-9_]{3,20}$")
# Minimum: 8 chars, at least 1 lowercase, 1 uppercase, 1 digit.
_PASSWORD_RE = re.compile(r"^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,64}$")


def validate_username(username: str) -> str:
    """
    Validate and normalize a username.

    Rules:
    - 3..20 characters
    - letters, digits, underscore only
    - no spaces

    Returns the normalized username (currently unchanged) or raises ValueError.
    """
    username = username.strip()
    if not _USERNAME_RE.match(username):
        raise ValueError(
            "Invalid username. Use 3–20 chars: letters/digits/underscore only."
        )
    return username


def validate_password(password: str) -> str:
    """
    Validate password against basic strength requirements.

    Rules:
    - 8..64 characters
    - at least 1 lowercase, 1 uppercase, 1 digit

    Returns the password unchanged or raises ValueError.
    """
    if not _PASSWORD_RE.match(password):
        raise ValueError(
            "Weak password. Use 8–64 chars with at least 1 lowercase, 1 uppercase, and 1 digit."
        )
    return password
