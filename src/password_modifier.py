"""
C.H.I.P.E.R.A - Password Input Modifier (R2)

Requirements covered:
- FR-2.1: Allow users to modify passwords manually.
- FR-2.2: Recheck passwords after modification.
- FR-2.3: Compare password strength scores before and after modification.
- FR-2.4: Display differences between analysis results.

Dependencies:
- strength_checker.py (R1)
- getpass (Python standard library)
- requests (used by R1)

Python version:
- Python 3.14 or newer for password masking with echo_char.

Place this file in the same directory as strength_checker.py.
"""

from getpass import getpass
from strength_checker import analyze_password


def compare_passwords(old_score, new_score):
    """Membandingkan skor password sebelum dan sesudah perubahan."""
    difference = new_score - old_score

    if difference > 0:
        result = "Password strength improved."
    elif difference < 0:
        result = "Password strength decreased."
    else:
        result = "Password strength remains unchanged."

    return difference, result



def main():
    """Menjalankan fitur Password Input Modifier."""
    print("=" * 40)
    print("        PASSWORD INPUT MODIFIER")
    print("=" * 40)

    old_password = getpass("\nEnter password     : ", echo_char="*")

    if len(old_password) == 0:
        print("[ERROR] Password cannot be empty.")
    else:
        # Menampilkan hasil awal sebagai acuan sebelum modifikasi.

        old_score, old_strength, old_breach = analyze_password(old_password)

        print("\nScore              :", old_score, "/ 6")
        print("Strength           :", old_strength)
        print("Breach Status      :", old_breach)

        new_password = getpass("\nEnter new password : ", echo_char="*")

        if len(new_password) == 0:
            print("[ERROR] Password cannot be empty.")
        else:

            # Menggunakan kembali fungsi R1 agar penilaian tetap konsisten.

            new_score, new_strength, new_breach = analyze_password(new_password)

            difference, result = compare_passwords(old_score, new_score)

            print("\n=== Comparison Result ===")

            print("\nPrevious Score     :", old_score, "/ 6")
            print("New Score          :", new_score, "/ 6")
            print("Score Difference   :", difference)

            print("\nPrevious Strength  :", old_strength)
            print("New Strength       :", new_strength)

            print("\nPrevious Breach    :", old_breach)
            print("New Breach         :", new_breach)

            print("\nResult:", result)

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


# Mencegah main() berjalan otomatis ketika modul di-import.
if __name__ == "__main__":
    main()

