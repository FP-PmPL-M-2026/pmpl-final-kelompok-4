
import hashlib
from getpass import getpass

import requests


def check_length(password):
    """Menghitung skor berdasarkan panjang password."""
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 15:
        score += 1

    return score


def check_characters(password):
    """Menghitung skor berdasarkan variasi karakter."""
    score = 0

    has_upper = False
    has_lower = False
    has_digit = False
    has_symbol = False

    for char in password:
        if char.isupper():
            has_upper = True
        if char.islower():
            has_lower = True
        if char.isdigit():
            has_digit = True
        if not char.isalnum() and not char.isspace():
            has_symbol = True

    # Setiap jenis karakter hanya memberikan maksimal satu poin.
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    return score


def check_common(password):
    """Mendeteksi penggunaan kata umum dalam password."""
    common_words = ["password", "qwerty", "admin"]

    # Mengabaikan perbedaan huruf kapital dan huruf kecil.
    password = password.lower()

    for word in common_words:
        if word in password:
            return True

    return False


def hash_password(password):
    """Menghasilkan hash untuk pengecekan kebocoran."""
    hash_value = hashlib.sha1(password.encode()).hexdigest().upper()

    # Hanya prefix yang dikirim untuk menjaga privasi password.
    prefix = hash_value[:5]
    suffix = hash_value[5:]

    return prefix, suffix


def parse_response(response_text, target):
    """Mencari suffix yang sesuai dan mengembalikan jumlah temuan."""
    result = 0

    try:
        # Memeriksa seluruh baris untuk mendeteksi respons yang rusak.
        for line in response_text.splitlines():
            suffix, count = line.split(":")
            count = int(count)

            if suffix == target:
                result = count

        return result

    except ValueError:
        # Respons yang tidak valid dianggap sebagai pengecekan gagal.
        return None


def process_response(status_code, response_text, suffix):
    """Memproses respons HTTP yang berhasil."""
    if status_code != 200:
        return None

    return parse_response(response_text, suffix)


def check_breach(password):
    """Memeriksa status kebocoran password melalui API."""
    prefix, suffix = hash_password(password)

    url = "https://api.pwnedpasswords.com/range/" + prefix

    try:
        # Padding mengurangi informasi yang dapat diketahui
        # melalui ukuran respons API.
        response = requests.get(
            url,
            headers={"Add-Padding": "true"},
            timeout=10
        )

        return process_response(
            response.status_code,
            response.text,
            suffix
        )

    except requests.exceptions.RequestException:
        # Analisis lokal tetap berjalan apabila koneksi API gagal.
        return None


def get_breach_status(count):
    """Menentukan status kebocoran berdasarkan jumlah temuan."""
    if count is None:
        return "Unknown"

    if count > 0:
        return "Breached"

    return "Not Found"


def get_strength(score):
    """Menentukan kategori kekuatan password berdasarkan skor."""
    if score >= 5:
        return "Strong"
    elif score >= 3:
        return "Medium"
    else:
        return "Weak"


def analyze_password(password):
    """Menggabungkan seluruh proses analisis password."""
    score = check_length(password) + check_characters(password)

    # Mengurangi skor tanpa membuat nilainya menjadi negatif.
    if check_common(password):
        score = max(0, score - 3)

    count = check_breach(password)
    breach_status = get_breach_status(count)

    # Password yang terdeteksi bocor langsung dikategorikan lemah.
    if breach_status == "Breached":
        score = 0

    strength = get_strength(score)

    return score, strength, breach_status


def main():
    """Menjalankan antarmuka fitur Password Strength Checker."""
    print("=== C.H.I.P.E.R.A ===")
    print("Password Strength Checker")

    password = getpass("Enter sample password: ", echo_char="*")

    if len(password) == 0:
        print("Password cannot be empty!")
        return

    score, strength, breach_status = analyze_password(password)

    print("Password length:", len(password))
    print("Score:", score, "/ 6")
    print("Strength:", strength)
    print("Breach Status:", breach_status)


# Mencegah main() berjalan otomatis ketika modul di-import.
if __name__ == "__main__":
    main()
