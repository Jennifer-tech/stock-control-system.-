import hashlib
import hmac
import os

from storage import ADMINS_FILE, save_json
from validators import (
    prompt_confirmation,
    prompt_int,
    prompt_non_empty,
    prompt_password,
)

HASH_ITERATIONS = 100_000

def hash_password(password: str) -> dict[str, str]:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        HASH_ITERATIONS,
    )
    return {
        "salt": salt.hex(),
        "hash": digest.hex()
    }

def verify_password(password: str, record: dict[str, str]) -> bool:
    try:
        salt = bytes.fromhex(record["salt"])
        stored_hash = record["hash"]
    except (keyError, ValueError):
        return False

    check = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        HASH_ITERATIONS,
    )
    return hmac.compare_digest(check.hex(), stored_hash)

def setup_initial_admin(admins: dict) -> bool:
    print("\nNo administrator accounts found. Let's create the first administrator.")
    username = prompt_non_empty("Enter new administrator username: ").lower()
    password = prompt_password("Enter password (min 12 characters): ")
    admins[username] = hash_password(password)

    if save_json(ADMINS_FILE, admins):
        print(f"Administrator '{username}' created successfully")
        return True
    return False

def login(admins: dict, max_attempts: int = 3) -> str | None:
    for attempt in range(1, max_attempts + 1):
        username = prompt_non_empty("Enter username: ").lower()
        password = input("Enter password: ")

        record = admins.get(username)
        if record and verify_password(password, record):
            print(f"Login successful. Welcome, {username}!")
            return username

        remaining = max_attempts - attempt
        if remaining > 0:
            print(f"Invalid credentials. You have {remaining} attempt(s) left.")
        else:
            print("Maximum login attempts exceeded. Exiting.")
    return None

def _select_admin(admins: dict, action: str) -> str | None:
    usernames = sorted(admins.keys())
    if not usernames:
        print("No administrators available.")
        return None

    print(f"\nSelect an administrator to {action}:")
    for idx, name in enumerate(usernames, start=1):
        print(f"{idx}. {name}")
    print("  0. Cancel")

    choice = prompt_int("Enter choice: ", min_value=0, max_value=len(usernames))
    if choice == 0:
        print("Operation cancelled.")
        return None
    return usernames[choice - 1]

def add_admin(admins: dict) -> None:
    username = prompt_non_empty("New username: ").lower()
    if username in admins:
        print(f"Error: Administrator '{username}' already exists.")
        return

    password = prompt_password("Enter password (min 12 characters): ")
    admins[username] = hash_password(password)

    if save_json(ADMINS_FILE, admins):
        print(f"Administrator '{username}' added successfully.")

def remove_admin(admins: dict, current_user: str) -> None:
    if len(admins) <= 1:
        print("Error: Cannot remove the last remaining administrator.")
        return

    target = _select_admin(admins, "remove")
    if target is None:
        return

    if target == current_user:
        print("Error: You cannot remove the account you are currently logged in with.")
        return

    if prompt_confirmation(f"Remove administrator '{target}'?"):
        del admins[target]
        if save_json(ADMINS_FILE, admins):
            print(f"Administrator '{target}' removed.")
    else:
        print("Removal cancelled.")


def reset_admin_password(admins: dict) -> None:
    target = _select_admin(admins, "reset password")
    if target is None:
        return

    new_password = prompt_password(f"New password for '{target}' (min 12 characters): ")
    admins[target] = hash_password(new_password)

    if save_json(ADMINS_FILE, admins):
        print(f"Password for '{target}' updated successfully.")