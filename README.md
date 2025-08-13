# Sistem Informasi OSIS

## Deskripsi Proyek
Sistem Informasi OSIS adalah aplikasi web berbasis **Python Flask** yang digunakan untuk mengelola informasi kegiatan OSIS, data anggota, dan pengumuman.  
Aplikasi ini memiliki fitur **sistem autentikasi** untuk mengamankan akses ke halaman dashboard dan fitur CRUD untuk data OSIS.

## Fitur Utama
- **Sistem Autentikasi**
  - Login dan logout menggunakan Flask-Login
  - Proteksi halaman agar hanya user terdaftar yang bisa mengakses dashboard
- **Manajemen Data Anggota OSIS**
  - Tambah, edit, hapus, dan lihat data anggota
- **Manajemen Kegiatan OSIS**
  - Publikasi jadwal kegiatan yang bisa dilihat tanpa login
  - Menandai kegiatan khusus seperti pelantikan
- **Manajemen Surat**
  - Menyimpan dan menampilkan data surat masuk/keluar
- **Tampilan Responsif**
  - Menggunakan Bootstrap agar nyaman diakses lewat HP maupun laptop

## Tech Stack

### Bahasa Pemrograman
- **Python** – Bahasa backend utama

### Framework & Library
- **Flask** – Framework web utama
- **Flask-WTF** – Mengelola dan memvalidasi form HTML dengan mudah
- **Flask-Login** – Mengatur autentikasi dan session login pengguna
- **Flask-SQLAlchemy** – ORM untuk mengelola database SQLite dengan mudah
- **Bootstrap** – Framework CSS untuk tampilan yang rapi dan responsif

### Database
- **SQLite** – Database ringan bawaan Python

### Version Control
- **Git** – Mengelola riwayat kode

### Editor
- **VS Code** atau editor lain sesuai kebutuhan

## Instalasi

1. **Clone repositori**
   ```bash
   git clone https://github.com/username/osis_app.git
   cd osis_app

