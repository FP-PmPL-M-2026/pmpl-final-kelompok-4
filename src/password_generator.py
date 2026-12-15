"""
C.H.I.P.E.R.A - Secure Password Generator (R4)

Requirements covered:
- FR-4.1: Generate a password automatically.
- FR-4.2: Let the user choose its length.
- FR-4.3: Let the user choose uppercase, lowercase, digits, and symbols.
- FR-4.4: Validate the configuration before generating.
- FR-4.5: Use Python's secrets module (cryptographically secure randomness).
- FR-4.6: Guarantee the requested length and every selected character type.
- FR-4.7: Generate another password without resetting configuration.
- FR-4.8: Copy the generated password to the clipboard (requires pyperclip).
- FR-4.9: Display the password clearly and allow show/hide.

Install clipboard dependency:
    py -m pip install pyperclip
"""

import secrets
import string

try:
    import pyperclip
except ImportError:
    pyperclip = None


CHARACTER_SETS = {
    "uppercase": string.ascii_uppercase,
    "lowercase": string.ascii_lowercase,
    "digits": string.digits,
    "symbols": "!@#$%^&*()-_=+[]{};:,.?/<>~",
}


def print_header():
    print("=" * 40)
    print("        SECURE PASSWORD GENERATOR")
    print("=" * 40)


def ask_password_length():
    while True:
        try:
            length = int(input("\nPassword length: ").strip())
        except ValueError:
            print("Invalid input. Please enter a whole number.")
            continue

        if length <= 0:
            print("Password length must be greater than zero.")
            continue
        return length


def ask_character_options():
    print("\nChoose character types to include:")
    print("[1] Uppercase letters (A-Z)")
    print("[2] Lowercase letters (a-z)")
    print("[3] Numbers (0-9)")
    print("[4] Symbols (!@#$...)")

    options = {
        "1": "uppercase",
        "2": "lowercase",
        "3": "digits",
        "4": "symbols",
    }

    while True:
        selected = input(
            "Enter choices separated by commas (example: 1,2,3,4): "
        ).strip()
        choices = [item.strip() for item in selected.split(",")]

        if not choices or any(choice not in options for choice in choices):
            print("Invalid selection. Choose only 1, 2, 3, or 4.")
            continue

        choices = list(dict.fromkeys(choices))
        return [options[choice] for choice in choices]


def generate_password(length, selected_types):
    """Generate a password using a cryptographically secure random source."""
    if not isinstance(length, int) or length <= 0:
        raise ValueError("Password length must be a positive integer.")
    if not selected_types:
        raise ValueError("Select at least one character type.")
    if any(category not in CHARACTER_SETS for category in selected_types):
        raise ValueError("An unsupported character type was selected.")
    if length < len(selected_types):
        raise ValueError(
            "Password length must be at least the number of selected "
            "character types."
        )

    selected_sets = [CHARACTER_SETS[name] for name in selected_types]
    all_allowed_characters = "".join(selected_sets)

    # Guarantee at least one character from every selected category.
    password_characters = [
        secrets.choice(character_set) for character_set in selected_sets
    ]

    # Fill the remaining positions using only the selected categories.
    for _ in range(length - len(password_characters)):
        password_characters.append(secrets.choice(all_allowed_characters))

    # Shuffle securely so guaranteed characters are not in predictable positions.
    secrets.SystemRandom().shuffle(password_characters)
    return "".join(password_characters)


def display_password(password, visible):
    if visible:
        print(f"\nGenerated Password: {password}")
    else:
        print(f"\nGenerated Password: {'*' * len(password)}")


def copy_to_clipboard(password):
    if pyperclip is None:
        print("\nClipboard feature requires pyperclip.")
        print("Install it with: py -m pip install pyperclip")
        return

    try:
        pyperclip.copy(password)
        print("\nPassword copied to clipboard.")
    except Exception:
        # Do not expose the password or exception details in an error message.
        print("\nCould not access the clipboard on this system.")
        print("You can select and copy the displayed password manually.")



def run_generator():
    print_header()
    length = ask_password_length()
    selected_types = ask_character_options()

    if length < len(selected_types):
        print(
            "\n[ERROR] Invalid configuration: password length must be at least "
            f"{len(selected_types)} because you selected "
            f"{len(selected_types)} character categories."
        )
        return

    password = generate_password(length, selected_types)
    visible = True

    while True:
        print("\n" + "-" * 40)
        display_password(password, visible)

        print("\nOptions:")
        print("[1] Generate Again")
        print("[2] Show/Hide Password")
        print("[3] Copy Password")
        print("[0] Finish")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            # Reuse the same configuration.
            password = generate_password(length, selected_types)
            print("\nA new password has been generated.")

        elif choice == "2":
            visible = not visible

        elif choice == "3":
            copy_to_clipboard(password)

        elif choice == "0":
            del password
            break

        else:
            print("[ERROR] Invalid option. Choose 0, 1, 2, or 3.")


def main():
    try:
        run_generator()

    except (KeyboardInterrupt, EOFError):
        print("\n\nGenerator closed.")
        return "0"

    # Navigasi antarfitur.
    print("\n" + "-" * 40)
    print("[1] Password Strength Checker")
    print("[2] Password Input Modifier")
    print("[3] Password Recommendations")
    print("[4] Secure Password Generator")
    print("[0] Back to Main Menu")

    while True:
        choice = input("Select Menu: ")

        if choice in ["0", "1", "2", "3", "4"]:
            return choice

        print("[ERROR] Invalid menu selection.")


if __name__ == "__main__":
    main()

