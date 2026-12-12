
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
    print("=== C.H.I.P.E.R.A ===")
    print("Password Input Modifier")

    old_password = getpass("Enter password: ", echo_char="*")

    if len(old_password) == 0:
        print("Password cannot be empty!")
        return

    # Menampilkan hasil awal sebagai acuan sebelum modifikasi.
    old_score, old_strength, old_breach = analyze_password(old_password)

    print("Score:", old_score, "/ 6")
    print("Strength:", old_strength)
    print("Breach Status:", old_breach)

    new_password = getpass("Enter new password: ", echo_char="*")

    if len(new_password) == 0:
        print("Password cannot be empty!")
        return

    # Menggunakan kembali fungsi R1 agar penilaian tetap konsisten.
    new_score, new_strength, new_breach = analyze_password(new_password)

    difference, result = compare_passwords(old_score, new_score)

    print("\n=== Comparison Result ===")

    print("Previous Score:", old_score, "/ 6")
    print("New Score:", new_score, "/ 6")
    print("Score Difference:", difference)

    print("\nPrevious Strength:", old_strength)
    print("New Strength:", new_strength)

    print("\nPrevious Breach:", old_breach)
    print("New Breach:", new_breach)

    print("\nResult:", result)


# Mencegah main() berjalan otomatis ketika modul di-import.
if __name__ == "__main__":
    main()
