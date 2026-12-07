# Tugas Praktikum Pengembangan Aplikasi Web

| Data | Keterangan |
|------|------------|
| **Nama** | Aryo Fajar Pratomo |
| **NIM** | 124140012 |
| **Kelas** | RA |
| **Mata Kuliah** | Pengembangan Aplikasi Web |
| **Program Studi** | Teknik Informatika, Institut Teknologi Sumatera |

Repository ini berisi tugas dan latihan praktikum setiap pertemuan. Setiap folder pertemuan memiliki README sendiri yang menjelaskan isi, cara menjalankan, dan screenshot hasilnya.

## Daftar Tugas

| Pertemuan | Materi | Teknologi | Folder |
|:---------:|--------|-----------|--------|
| 1 | JavaScript Dasar: Mini POS (validasi form, kalkulator, localStorage) dan latihan modul | HTML, CSS, JavaScript | [pertemuan 1](./aryofajarpratomo_124140012_pertemuan%201) |
| 2 | Fitur modern JavaScript (ES6+): Personal Dashboard dan latihan modul | HTML, CSS, JavaScript ES6+ | [pertemuan2](./aryofajarpratomo_124140012_pertemuan2) |
| 3 | React Basics: aplikasi Manajemen Buku dan latihan modul | React, Vite | [pertemuan3](./aryofajarpratomo_124140012_pertemuan3) |
| 4 | Python Dasar: penghitung BMI, pengelolaan nilai mahasiswa, modul matematika, dan latihan modul | Python 3 | [pertemuan4](./aryofajarpratomo_124140012_pertemuan4) |
| 5 | Python OOP: Sistem Manajemen Perpustakaan Sederhana (abstract class, inheritance, encapsulation, polymorphism) dan latihan modul | Python 3 | [pertemuan5](./aryofajarpratomo_124140012_pertemuan5) |
| 6 | Pyramid Framework: RESTful API Manajemen Matakuliah (CRUD, validasi, migrasi Alembic) dan latihan modul CRUD Mahasiswa | Pyramid, SQLAlchemy, Alembic, PostgreSQL | [pertemuan6](./aryofajarpratomo_124140012_pertemuan6) |
| 7 | Basis Data: REST API Perpustakaan dengan relasi Penulis–Buku (CRUD, Marshmallow, service layer, migrasi Alembic, pytest) dan latihan modul ProductsAPI | Pyramid, SQLAlchemy, Alembic, Marshmallow, PostgreSQL, pytest | [pertemuan7](./aryofajarpratomo_124140012_pertemuan7) |

## Struktur Repository

```
pemrograman_web_itera_124140012/
├── aryofajarpratomo_124140012_pertemuan 1/   # JavaScript Dasar – Mini POS
├── aryofajarpratomo_124140012_pertemuan2/    # JavaScript ES6+ – Personal Dashboard
├── aryofajarpratomo_124140012_pertemuan3/    # React – Manajemen Buku
├── aryofajarpratomo_124140012_pertemuan4/    # Python Dasar
├── aryofajarpratomo_124140012_pertemuan5/    # Python OOP – Sistem Perpustakaan
├── aryofajarpratomo_124140012_pertemuan6/    # Pyramid – API Manajemen Matakuliah
├── aryofajarpratomo_124140012_pertemuan7/    # SQLAlchemy & Alembic – API Perpustakaan
├── .gitattributes
├── .gitignore
└── README.md
```

## Cara Menjalankan

| Pertemuan | Cara menjalankan |
|-----------|------------------|
| 1–2 | Buka `index.html` di browser, atau gunakan ekstensi Live Server di VS Code. |
| 3 | Masuk ke folder proyek, lalu jalankan `npm install` dan `npm run dev`. |
| 4 | Masuk ke folder pertemuan, lalu jalankan `python tugas1_bmi.py`, `python tugas2_nilai_mahasiswa.py`, dan `python main.py`. |
| 5 | Masuk ke folder `tugas_perpustakaan`, lalu jalankan `python main.py` (demo) atau `python main.py --menu` (menu interaktif). |
| 6 | Masuk ke folder proyek Pyramid, lalu jalankan `pip install -e ".[testing]"`, `alembic -c development.ini upgrade head`, `python -m pyramid_mahasiswa.scripts.initialize_db development.ini`, dan `pserve development.ini --reload` (butuh PostgreSQL). |
| 7 | Masuk ke `Tugas/aryofajarpratomo_124140012_pertemuan7`, salin `.env.example` menjadi `.env`, lalu jalankan `pip install -e ".[testing]"`, `alembic -c development.ini upgrade head`, `python -m perpustakaan_api.scripts.initialize_db`, `pserve development.ini`, dan `pytest -v` (butuh PostgreSQL). |

Rincian lengkap ada di README masing-masing folder.
