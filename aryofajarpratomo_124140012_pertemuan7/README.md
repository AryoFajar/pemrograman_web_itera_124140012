# Praktikum PAW – Pertemuan 7: Basis Data (SQLAlchemy, Alembic & Pyramid)

```text
aryofajarpratomo_124140012_pertemuan7/
├── Modul dan Latihan/              # hands-on mengikuti modul Langkah 1–8 (ProductsAPI)
│   ├── README.md
│   └── products_api/
├── Tugas/                          # tugas praktikum: PerpustakaanAPI (Penulis 1–N Buku)
│   └── aryofajarpratomo_124140012_pertemuan7/
│       ├── README.md               # identitas, relasi model, instalasi, migrasi, pserve, pytest
│       ├── perpustakaan_api/
│       └── tests/
└── Screenshot/                     # screenshot hasil tugas, terurut
    ├── 01_Setup_Database/          # buat DB, migrasi Alembic, seeding, cek tabel, pserve (10)
    ├── 02_Endpoint_Penulis/        # 13 pengujian endpoint penulis
    ├── 03_Endpoint_Buku/           # 13 pengujian endpoint buku + CORS
    └── 04_Pengujian/               # hasil pytest
```

## Ringkasan

| Bagian | Isi |
|--------|-----|
| Modul dan Latihan | REST API produk dari modul: model `Product`, migrasi Alembic, schema Marshmallow, `ProductService` (soft delete), endpoint CRUD `/api/v1/products`, CORS, dan unit test. |
| Tugas | REST API perpustakaan dengan 2 model berelasi (`Penulis` 1–N `Buku`), CRUD lengkap untuk keduanya, validasi Marshmallow, service layer, migrasi Alembic, dan 14 unit test pytest. |

## Catatan database

Modul dan Tugas memakai database terpisah: `products_api_db` dan `perpustakaan_api_db`. Koneksi diatur
lewat file `.env` di masing-masing proyek (salin dari `.env.example`).
