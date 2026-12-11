# PROJECT REQUIREMENT LIST

## 1. Functional Requirements

### R1 – Password Strength Checker
- **FR-1.1:** Program dapat menerima input password dari pengguna.
- **FR-1.2:** Program dapat memeriksa kompleksitas password berdasarkan panjang dan variasi karakter (huruf besar, huruf kecil, angka, dan simbol).
- **FR-1.3:** Program dapat mendeteksi pola password yang umum atau mudah ditebak.
- **FR-1.4:** Program dapat menentukan dan menampilkan tingkat kekuatan password.
- **FR-1.5:** Program dapat memeriksa status kebocoran password melalui API eksternal.

### R2 – Password Input Modifier
- **FR-2.1:** Program memungkinkan pengguna mengubah password secara manual.
- **FR-2.2:** Program dapat memeriksa kembali password setelah diubah.
- **FR-2.3:** Program dapat membandingkan skor kekuatan password sebelum dan sesudah perubahan.
- **FR-2.4:** Program dapat menampilkan perbedaan hasil pemeriksaan.

### R3 – Password Recommendations
- **FR-3.1:** Program dapat memberikan rekomendasi password berdasarkan input.
- **FR-3.2:** Program dapat memberikan peringatan apabila password terindikasi pernah bocor.
- **FR-3.3:** Program dapat memberikan saran untuk meningkatkan kekuatan password.

### R4 – Generate Secure Password
- **FR-4.1:** Program dapat menghasilkan password secara acak.
- **FR-4.2:** Program memungkinkan pengguna menentukan panjang password.
- **FR-4.3:** Program memungkinkan pengguna memilih jenis karakter yang digunakan (huruf besar, huruf kecil, angka, dan simbol).
- **FR-4.4:** Program dapat menampilkan password yang dihasilkan.
- **FR-4.5** Program dapat langsung menghasilkan ulang password berbeda dengan spesifikasi yang sama.

## 2. Non-Functional Requirements

- **NFR-1 (Security):** Password harus diproses secara aman dan tidak disimpan tanpa persetujuan pengguna.
- **NFR-2 (Security):** Password asli tidak boleh dikirim langsung ke API pemeriksaan kebocoran.
- **NFR-3 (Performance):** Proses pemeriksaan password harus berlangsung dalam waktu yang wajar.
- **NFR-4 (Reliability):** Program harus dapat menangani input tidak valid dan kegagalan koneksi API tanpa mengalami crash.
- **NFR-5 (Usability):** Program harus memiliki antarmuka CLI yang sederhana dan mudah dipahami.
- **NFR-6 (Compatibility):** Program dapat dijalankan melalui terminal pada sistem operasi yang ditargetkan.
- **NFR-7 (Maintainability):** Setiap fitur sebaiknya memiliki fungsi atau modul terpisah agar kode mudah dikembangkan dan diperbaiki.
- **NFR-8 (Accuracy):** Hasil pemeriksaan dan rekomendasi harus konsisten berdasarkan kriteria yang telah ditentukan.