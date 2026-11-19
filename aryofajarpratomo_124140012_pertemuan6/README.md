# Praktikum PAW – Pertemuan 6: Pyramid Framework

```text
Pertemuan6/
├── Modul dan Latihan/            # praktikum mengikuti modul (CRUD Mahasiswa)
│   ├── README.md
│   └── pyramid_mahasiswa/
├── Tugas/                        # tugas praktikum: Manajemen Matakuliah
│   └── aryofajarpratomo_124140012_pertemuan6/
│       ├── README.md             # identitas, deskripsi API, langkah setup, screenshot
│       ├── screenshots/          # salinan folder Screenshot (dipakai di README)
│       └── pyramid_mahasiswa/
└── Screenshot/                   # screenshot hasil tugas, terurut
    ├── 01_Setup_Database/        # migrasi, seeding, cek tabel, pserve (5 gambar)
    ├── 02_Endpoint_Mahasiswa/    # 7 pengujian endpoint mahasiswa
    └── 03_Endpoint_Matakuliah/   # 13 pengujian endpoint matakuliah
```

## Catatan database

Modul dan Tugas memakai database yang sama (`pyramid_mahasiswa`). Migrasi Matakuliah di Tugas dibangun di atas migrasi Mahasiswa dari Modul (revisi yang sama). Jadi kalau Modul sudah dijalankan, cukup jalankan `alembic -c development.ini upgrade head` di folder Tugas.
