MIN_PASSWORD_LENGTH = 12

def prompt_non_empty(message: str) -> str:
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Error: Input cannot be empty. Please try again.")

def prompt_password(message: str = "Enter password") -> str:
    while True:
        password = input(message)
        if len(password) < MIN_PASSWORD_LENGTH:
            print(f"Error: Password must be at least {MIN_PASSWORD_LENGTH} characters long. Please try again.")
            continue
        if password.strip() == "":
            print("Error: Password cannot consist only of spaces.")
            continue
        return password

def prompt_int(message: str, min_value: int | None = None, max_value: int | None = None) -> int:
    while True:
        raw = input(message).strip()
        try:
            number = int(raw)
        except ValueError:
            print("Error: Input must be an integer. Please try again.")
            continue

        if min_value is not None and number < min_value:
            print(f"Error: Input must be at least {min_value}. Please try again.")
            continue
        if max_value is not None and number > max_value:
            print(f"Error: Input must be at most {max_value}. Please try again.")
            continue
        return number

def prompt_confirmation(message: str) -> bool:
    while True:
        choice = input(message + " (y/n): ").strip().lower()
        if choice in ['y', "yes"]:
            return True
        elif choice in ['n', "no"]:
            return False
        print("Error: Please enter 'y' for yes or 'n' for no.")