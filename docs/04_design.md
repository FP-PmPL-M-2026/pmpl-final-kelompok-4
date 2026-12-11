# System Design – C.H.I.P.E.R.A

**Central Hub for Interactive Password Evaluation, Recommendations, and Assistance**

## 1. Design Overview

C.H.I.P.E.R.A merupakan aplikasi berbasis Command Line Interface (CLI) yang dikembangkan menggunakan bahasa pemrograman Python untuk membantu pengguna mengevaluasi, memodifikasi, dan menghasilkan password.

Sistem menyediakan empat fitur utama:

- Password Strength Checker (R1).
- Password Input Modifier (R2).
- Password Recommendations (R3).
- Secure Password Generator (R4).

Desain sistem berfokus pada kemudahan penggunaan, keamanan, privasi pengguna, dan modularitas program.

Sistem tidak menggunakan database lokal untuk menyimpan password pengguna. Pengecekan kebocoran password dilakukan melalui layanan eksternal Pwned Passwords API.

## 2. Design Principles

Sistem menerapkan beberapa prinsip desain:

- **Simplicity:** Antarmuka terminal dibuat sederhana dan mudah dipahami.
- **Consistency:** Format menu, input, dan output dibuat konsisten.
- **Modularity:** Setiap fitur utama dipisahkan menjadi modul yang memiliki tanggung jawab masing-masing.
- **Privacy:** Password pengguna tidak disimpan secara permanen maupun dikirim secara langsung ke API.
- **User-Friendly:** Sistem menyediakan instruksi dan informasi hasil analisis yang jelas.
- **Error Handling:** Sistem menangani input tidak valid dan kegagalan koneksi API.

## 3. System Architecture

Sistem menggunakan arsitektur modular dengan satu program utama yang menghubungkan seluruh fitur.

```
              User
                |
         CLI Interface
            main.py
                |
    +-----------+-----------+
    |           |           |
 checker.py  modifier.py    |
    R1          R2          |
    |                       |
    |       +---------------+
    |       |               |
    |  recommendations.py generator.py
    |       R3              R4
    |
Pwned Passwords API
```

Setiap modul dapat dikembangkan dan diuji secara terpisah sebelum diintegrasikan ke dalam program utama.

## 4. Module Design

| Module | Requirement | Responsibility |
|---|---|---|
| main.py | R1–R4 | Mengatur menu utama dan navigasi sistem. |
| checker.py | R1 | Melakukan analisis kekuatan dan pengecekan kebocoran password. |
| modifier.py | R2 | Menerima perubahan password dan membandingkan hasil analisis. |
| recommendations.py | R3 | Memberikan rekomendasi peningkatan keamanan password. |
| generator.py | R4 | Menghasilkan password secara acak dan aman. |

## 5. User Interface Design

Antarmuka sistem menggunakan teks dan menu interaktif melalui terminal.

### 5.1 Main Menu

```
========================================
              C.H.I.P.E.R.A
========================================

1. Password Strength Checker
2. Password Input Modifier
3. Password Recommendations
4. Secure Password Generator
0. Exit

========================================
Select Menu:
```

### 5.2 Password Strength Checker (R1)

```
========================================
       PASSWORD STRENGTH CHECKER
========================================

Enter password: ***********

Password length : 11
Score           : 5 / 6
Strength        : Strong
Breach Status   : Not Found

----------------------------------------
[0] Back to Main Menu
```

Sistem melakukan evaluasi berdasarkan panjang password, variasi karakter, pola umum, dan status kebocoran.

### 5.3 Password Input Modifier (R2)

```
========================================
        PASSWORD INPUT MODIFIER
========================================

Enter password     : ********
Enter new password : ***************

Previous Score : 3 / 6
New Score      : 6 / 6

Previous Strength : Medium
New Strength      : Strong

Result: Password strength improved.

----------------------------------------
[0] Back to Main Menu
```

Sistem membandingkan hasil analisis password sebelum dan sesudah dimodifikasi oleh pengguna.

### 5.4 Password Recommendations (R3)

```
========================================
        PASSWORD RECOMMENDATIONS
========================================

Enter password: ********

Recommendations:
- Increase password length.
- Avoid common password patterns.
- Use a unique password.

----------------------------------------
[0] Back to Main Menu
```

Sistem memberikan rekomendasi berdasarkan hasil evaluasi password.

### 5.5 Secure Password Generator (R4)

```
========================================
        SECURE PASSWORD GENERATOR
========================================

Password length: 16

Generated Password: [Generated Result]

----------------------------------------
[1] Generate Again
[0] Back to Main Menu
```

Sistem menghasilkan password secara acak berdasarkan parameter yang diberikan pengguna.

## 6. Password Evaluation Design

Sistem menggunakan metode penilaian berbasis skor dengan nilai maksimum 6.

| Criteria | Score |
|---|---:|
| Password length ≥ 8 | +1 |
| Password length ≥ 15 | +1 |
| Contains uppercase letters | +1 |
| Contains lowercase letters | +1 |
| Contains numbers | +1 |
| Contains symbols | +1 |

Sistem mengurangi skor sebanyak 3 poin apabila menemukan pola password umum, dengan skor minimum 0.

Apabila password terdeteksi dalam database kebocoran, skor diubah menjadi 0.

### Strength Classification

| Score | Classification |
|---|---|
| 0–2 | Weak |
| 3–4 | Medium |
| 5–6 | Strong |

Penilaian tersebut merupakan heuristik untuk memberikan gambaran kekuatan password dan bukan jaminan keamanan secara mutlak.

### Breach Status

| Status | Description |
|---|---|
| Breached | Password ditemukan dalam data kebocoran. |
| Not Found | Password tidak ditemukan dalam data pengecekan. |
| Unknown | Pengecekan tidak berhasil dilakukan. |

## 7. Interaction Flow

Sistem memiliki alur interaksi sebagai berikut:

1. Pengguna menjalankan aplikasi melalui terminal.
2. Sistem menampilkan menu utama.
3. Pengguna memilih fitur yang tersedia.
4. Sistem menerima dan memvalidasi input.
5. Modul yang sesuai memproses permintaan pengguna.
6. Sistem menampilkan hasil pemrosesan.
7. Pengguna dapat kembali ke menu utama atau keluar dari aplikasi.

## 8. Input & Output Design

### Input

Input diberikan melalui keyboard menggunakan terminal.

Contoh:

- Pilihan menu.
- Password yang akan dievaluasi.
- Password yang telah dimodifikasi.
- Panjang password yang akan dihasilkan.

Input password ditampilkan dalam bentuk karakter masking untuk menjaga privasi pengguna.

### Output

Sistem menampilkan informasi dalam bentuk teks, seperti:

- Panjang password.
- Skor kekuatan password.
- Kategori kekuatan password.
- Status kebocoran password.
- Perbandingan hasil modifikasi password.
- Rekomendasi peningkatan keamanan.
- Password yang dihasilkan.
- Pesan keberhasilan dan kesalahan.

## 9. Error Handling

Sistem menyediakan pesan kesalahan yang mudah dipahami.

Contoh:

```
[ERROR] Invalid menu selection.
[ERROR] Password cannot be empty.
[ERROR] Invalid password length.
[ERROR] Unable to connect to the API.
```

Apabila koneksi API gagal, sistem tetap melakukan analisis kekuatan password secara lokal dan menampilkan status kebocoran sebagai Unknown.

Contoh pesan keberhasilan:

```
[SUCCESS] Password analysis completed.
[SUCCESS] Password strength improved.
[SUCCESS] Password generated successfully.
```

## 10. Security & Privacy Design

Sistem menerapkan beberapa mekanisme untuk menjaga privasi pengguna:

- Password input menggunakan masking.
- Password pengguna tidak disimpan dalam database maupun file.
- Password asli tidak dikirim secara langsung ke layanan eksternal.
- Pengecekan kebocoran menggunakan mekanisme partial hash dan pencocokan secara lokal.
- Kegagalan pengecekan tidak dianggap sebagai indikasi bahwa password aman.
- Pengujian sistem menggunakan password contoh, bukan kredensial akun pengguna.

## 11. Navigation Design

Navigasi sistem menggunakan pilihan angka pada setiap menu.

Standar navigasi:

- `0`: Kembali ke menu utama atau keluar dari aplikasi.
- `1, 2, 3, ...`: Memilih fitur atau tindakan yang tersedia.

Setiap fitur menyediakan opsi navigasi yang jelas sehingga pengguna dapat berpindah antarmenu dengan mudah.