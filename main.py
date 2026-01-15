from __future__ import annotations

from utils.validators import validate_password, validate_username


def prompt_choice() -> str:
    print("\nSecure Login CLI")
    print("1) Register")
    print("2) Login")
    print("3) Exit")
    return input("Select an option: ").strip()


def handle_register() -> None:
    print("\n== Register ==")
    try:
        username = validate_username(input("Username: "))
        password = validate_password(input("Password: "))
    except ValueError as exc:
        print(f"Error: {exc}")
        return

    # Temporary placeholder: we will implement storage + hashing next.
    print(f"OK (placeholder): would create user '{username}' with a validated password ({len(password)} chars).")


def handle_login() -> None:
    print("\n== Login ==")
    username = input("Username: ").strip()
    password = input("Password: ").strip()
    # Temporary placeholder: we will implement verification + rate limiting next.
    print(f"OK (placeholder): would attempt login for '{username}' (password length {len(password)}).")


def main() -> None:
    while True:
        choice = prompt_choice()
        if choice == "1":
            handle_register()
        elif choice == "2":
            handle_login()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()