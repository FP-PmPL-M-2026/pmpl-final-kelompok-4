"""
C.H.I.P.E.R.A - Password Recommendations (R3)

Dependencies:
- strength_checker.py (R1)
- requests (used by R1)

Place this file in the same directory as strength_checker.py.
"""

import secrets
import string
from getpass import getpass

from strength_checker import analyze_password, check_common


def get_password_weaknesses(password):
    """Identify local weaknesses without making another API request."""
    weaknesses = []

    if len(password) < 15:
        weaknesses.append("Increase password length (aim for at least 15 characters).")

    if not any(char.isupper() for char in password):
        weaknesses.append("Add uppercase letters.")

    if not any(char.islower() for char in password):
        weaknesses.append("Add lowercase letters.")

    if not any(char.isdigit() for char in password):
        weaknesses.append("Add numbers.")

    if not any(not char.isalnum() and not char.isspace() for char in password):
        weaknesses.append("Add special characters.")

    if check_common(password):
        weaknesses.append("Avoid common password patterns or words.")

    return weaknesses


def generate_secure_password(length=20):
    """Generate a new random password with all four character categories."""
    if length < 15:
        length = 15

    uppercase = string.ascii_uppercase
    lowercase = string.ascii_lowercase
    digits = string.digits
    symbols = "!@#$%^&*()-_=+?"

    # Guarantee at least one character from each category.
    password_chars = [
        secrets.choice(uppercase),
        secrets.choice(lowercase),
        secrets.choice(digits),
        secrets.choice(symbols),
    ]

    all_characters = uppercase + lowercase + digits + symbols

    for _ in range(length - len(password_chars)):
        password_chars.append(secrets.choice(all_characters))

    # Securely shuffle the characters.
    secrets.SystemRandom().shuffle(password_chars)

    return "".join(password_chars)


def strengthen_password(password, breach_status):
    """
    Produce a suggested replacement.
    A breached or common-pattern password is replaced with a new,
    unrelated random password rather than being extended.
    """
    if breach_status in ("Breached", "Unknown") or check_common(password):
        return generate_secure_password()

    # Add a random suffix to preserve the user's original password
    # while improving length and character variety.
    suffix = generate_secure_password(length=12)
    return password + suffix


def generate_recommendations(password, breach_status):
    """Create recommendations based on R1's result and local checks."""
    recommendations = get_password_weaknesses(password)

    if breach_status == "Breached":
        recommendations.insert(
            0,
            "This password was found in known data breaches. Stop using it and replace it immediately."
        )
    elif breach_status == "Unknown":
        recommendations.append(
            "The breach check could not be completed. Check your connection and verify the password again."
        )

    if not recommendations:
        recommendations.append(
            "No major weaknesses were detected. Keep this password unique and do not reuse it."
        )

    # Remove duplicate recommendations while preserving their order.
    return list(dict.fromkeys(recommendations))



def main():
    """Run the Password Recommendations interface."""
    print("=" * 40)
    print("        PASSWORD RECOMMENDATIONS")
    print("=" * 40)

    # Match R1's password-entry privacy: input is hidden.
    try:
        password = getpass("\nEnter password: ", echo_char="*")
    except TypeError:
        password = getpass("\nEnter password: ")

    if not password:
        print("[ERROR] Password cannot be empty.")
    else:
        print("\nChecking password...")

        try:
            # Menggunakan kembali fungsi analisis dari R1.
            _score, _strength, breach_status = analyze_password(password)

        except Exception:
            print("[ERROR] Password analysis failed. Please try again.")

        else:
            recommendations = generate_recommendations(password, breach_status)
            strengthened_password = strengthen_password(password, breach_status)

            print("\nBreach Status:", breach_status)
            print("\nRecommendations:")

            for recommendation in recommendations:
                print("- " + recommendation)

            print("\nStrengthened Password:")
            print(strengthened_password)

            del strengthened_password

        del password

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

