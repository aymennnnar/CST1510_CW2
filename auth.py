from pathlib import Path
import bcrypt

USERS_FILE = Path(__file__).parent / "DATA" / "users.txt"


def generate_hash(password: str) -> str:
    """Turn a password into a bcrypt hash, returned as text."""
    byte_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(byte_password, salt)
    return hashed.decode("utf-8")


def is_valid_hash(password: str, hashed: str) -> bool:
    """True if the password matches the stored hash."""
    return bcrypt.checkpw(password.encode("utf-8"), hashed.encode("utf-8"))


def user_exists(username: str, path: Path = USERS_FILE) -> bool:
    """True if this username is already in the file."""
    if not path.exists():
        return False
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()
            if not line or "," not in line:
                continue
            stored_name, _ = line.split(",", 1)
            if stored_name.lower() == username.strip().lower():
                return True
    return False


def register_user(username: str, password: str, path: Path = USERS_FILE) -> tuple[bool, str]:
    """Add a new user. Returns (True or False, a message)."""
    username = username.strip()
    if username == "" or "," in username:
        return False, "Username cannot be empty or contain a comma."
    if len(password) < 8:
        return False, "Password must be at least 8 characters."
    if user_exists(username, path):
        return False, "That username is already taken."

    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "a", encoding="utf-8") as file:
        file.write(f"{username},{generate_hash(password)}\n")
    return True, "Registered. You can log in now."


def login_user(username: str, password: str, path: Path = USERS_FILE) -> tuple[bool, str]:
    """Check a username and password. Returns (True or False, a message)."""
    username = username.strip()
    if path.exists():
        with open(path, "r", encoding="utf-8") as file:
            for line in file:
                line = line.strip()
                if not line or "," not in line:
                    continue
                stored_name, stored_hash = line.split(",", 1)
                if stored_name.lower() == username.lower():
                    if is_valid_hash(password, stored_hash):
                        return True, "Welcome back!"
                    break
    return False, "Wrong username or password."


def main() -> None:
    """A small menu to try it out."""
    while True:
        print("\n1. Register\n2. Log in\n3. Exit")
        choice = input("> ").strip()
        if choice == "3":
            print("Goodbye!")
            break
        if choice in ("1", "2"):
            name = input("Username: ")
            password = input("Password: ")
            if choice == "1":
                ok, message = register_user(name, password)
            else:
                ok, message = login_user(name, password)
            print(("OK: " if ok else "NO: ") + message)


if __name__ == "__main__":
    main()