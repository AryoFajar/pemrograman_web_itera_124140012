# Tugas Pertemuan 7: PerpustakaanAPI (REST API Penulis & Buku)

| Data | Keterangan |
|------|------------|
| **Nama** | Aryo Fajar Pratomo |
| **NIM** | 124140012 |
| **Kelas** | RA |
| **Mata Kuliah** | Pengembangan Aplikasi Web |
| **Materi** | Basis Data: SQLAlchemy, Alembic & Pyramid |

Backend REST API perpustakaan yang dibangun dengan **Pyramid**, **SQLAlchemy 2**, **Alembic**,
**PostgreSQL**, dan **Marshmallow**, mengikuti arsitektur berlapis dari modul
(Models → Schemas → Services → Views).

## Relasi Model

```text
┌──────────────────────────┐ 1        N ┌───────────────────────────────┐
│ penulis                  │────────────│ buku                          │
├──────────────────────────┤            ├───────────────────────────────┤
│ id          PK           │            │ id            PK              │
│ nama        varchar(100) │            │ judul         varchar(200)    │
│ email       UNIQUE       │            │ isbn          UNIQUE          │
│ negara      varchar(50)  │            │ tahun_terbit  integer         │
│ biografi    text         │            │ stok          integer         │
│ created_at / updated_at  │            │ sinopsis      text            │
└──────────────────────────┘            │ penulis_id    FK → penulis.id │
                                        │ created_at / updated_at       │
                                        └───────────────────────────────┘
```

- **Penulis → Buku: one-to-many.** Satu penulis bisa memiliki banyak buku, setiap buku dimiliki satu penulis.
- Kolom `buku.penulis_id` adalah **foreign key** ke `penulis.id` dengan `ON DELETE RESTRICT`.
- Di SQLAlchemy relasinya dua arah: `Penulis.buku` dan `Buku.penulis` (`relationship` + `back_populates`).
- Kedua model mewarisi `BaseModel` (abstrak) yang menyediakan `id`, `created_at`, dan `updated_at`.

## Aturan bisnis (service layer)

| Aturan | Respons |
|--------|---------|
| Email penulis harus unik | `409 Conflict` |
| ISBN buku harus unik | `409 Conflict` |
| Buku hanya bisa dibuat/dipindah ke penulis yang ada | `404 Not Found` (field `penulis_id`) |
| Penulis yang masih memiliki buku tidak boleh dihapus | `409 Conflict` |
| ISBN tidak bisa diubah lewat PUT | field diabaikan oleh `BukuUpdateSchema` |

## Validasi (Marshmallow)

| Field | Aturan |
|-------|--------|
| `penulis.nama` | wajib, 2–100 karakter |
| `penulis.email` | wajib, format email valid |
| `buku.judul` | wajib, 1–200 karakter |
| `buku.isbn` | wajib, 10 atau 13 digit (boleh memakai tanda hubung) |
| `buku.tahun_terbit` | wajib, 1450 sampai tahun sekarang |
| `buku.stok` | bilangan bulat ≥ 0 (default 0) |
| `buku.penulis_id` | wajib saat POST, ≥ 1 |

Field `id`, `created_at`, `updated_at`, `jumlah_buku`, dan data relasi bersifat `dump_only`
(hanya muncul di respons, tidak bisa dikirim klien).

## Endpoint

| Method | Endpoint | Keterangan | Status sukses |
|--------|----------|------------|---------------|
| GET | `/api/v1/penulis` | Semua penulis (`?nama=` untuk pencarian) | 200 |
| POST | `/api/v1/penulis` | Tambah penulis | 201 |
| GET | `/api/v1/penulis/{id}` | Detail penulis + daftar bukunya | 200 |
| PUT | `/api/v1/penulis/{id}` | Ubah penulis (parsial) | 200 |
| DELETE | `/api/v1/penulis/{id}` | Hapus penulis (jika tidak punya buku) | 204 |
| GET | `/api/v1/penulis/{id}/buku` | Semua buku milik penulis | 200 |
| GET | `/api/v1/buku` | Semua buku (`?penulis_id=` untuk filter) | 200 |
| POST | `/api/v1/buku` | Tambah buku | 201 |
| GET | `/api/v1/buku/{id}` | Detail buku + data penulis | 200 |
| PUT | `/api/v1/buku/{id}` | Ubah buku (parsial) | 200 |
| DELETE | `/api/v1/buku/{id}` | Hapus buku | 204 |

Semua error dikembalikan dalam format `{"errors": {"<field>": ["pesan"]}}`. CORS aktif untuk semua
endpoint (termasuk preflight `OPTIONS`).

## Struktur Proyek

```text
aryofajarpratomo_124140012_pertemuan7/
├── .env.example                # contoh konfigurasi database
├── development.ini / production.ini / testing.ini
├── pyproject.toml
├── perpustakaan_api/
│   ├── __init__.py             # main(): URL DB dari .env, JSON renderer, CORS
│   ├── routes.py
│   ├── alembic/
│   │   ├── env.py              # PostgreSQL untuk development, SQLite untuk testing
│   │   └── versions/           # migrasi: create penulis dan buku tables
│   ├── models/                 # meta.py, base.py, penulis.py, buku.py
│   ├── schemas/                # penulis.py, buku.py (Marshmallow)
│   ├── services/               # penulis.py, buku.py, exceptions.py
│   ├── views/                  # penulis.py, buku.py, cors.py, utils.py, default.py
│   └── scripts/initialize_db.py  # seeding 3 penulis & 5 buku
└── tests/
    ├── conftest.py
    ├── test_models.py          # relasi model
    ├── test_penulis_api.py     # 7 test endpoint penulis
    └── test_buku_api.py        # 6 test endpoint buku
```

## Instalasi & Konfigurasi

Kebutuhan: Python 3.10–3.13 dan PostgreSQL 12+.

```powershell
# 1. Virtual environment (dari folder pertemuan7)
python -m venv venv
.\venv\Scripts\Activate.ps1

# 2. Install proyek + dependensi
cd Tugas\aryofajarpratomo_124140012_pertemuan7
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"

# 3. Konfigurasi .env (sesuaikan user/password/port PostgreSQL)
copy .env.example .env
```

Isi `.env`:

```ini
DB_USER=postgres
DB_PASSWORD=postgres
DB_HOST=localhost
DB_PORT=5432
DB_NAME=perpustakaan_api_db
```

Buat database-nya:

```powershell
psql -U postgres -h localhost -c "CREATE DATABASE perpustakaan_api_db;"
```

## Migrasi Alembic

```powershell
# Terapkan migrasi (membuat tabel penulis & buku)
alembic -c development.ini upgrade head

# Melihat riwayat / revisi aktif
alembic -c development.ini history
alembic -c development.ini current

# (Jika model diubah) membuat migrasi baru
alembic -c development.ini revision --autogenerate -m "pesan perubahan"

# Rollback satu langkah
alembic -c development.ini downgrade -1
```

## Seeding & Menjalankan Server

```powershell
python -m perpustakaan_api.scripts.initialize_db
pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`. Contoh:

```powershell
curl http://localhost:6543/api/v1/penulis/1
curl -X POST http://localhost:6543/api/v1/buku -H "Content-Type: application/json" -d '{\"judul\": \"Pulang\", \"isbn\": \"978-602-08-2212-9\", \"tahun_terbit\": 2015, \"penulis_id\": 3}'
```

## Menjalankan Unit Test

```powershell
pytest -v
```

Test memakai SQLite (`testing.ini`), jadi tidak mengganggu database PostgreSQL development.
Ada 14 test: 1 test relasi model, 7 test endpoint penulis, dan 6 test endpoint buku.

## Screenshot

Semua screenshot ada di folder [`../../Screenshot`](../../Screenshot), diurutkan per bagian:

**01 – Setup Database**

| No | Keterangan |
|----|------------|
| 01 | [Membuat database](../../Screenshot/01_Setup_Database/01_buat_database.png) |
| 02 | [Alembic autogenerate](../../Screenshot/01_Setup_Database/02_alembic_revision_autogenerate.png) |
| 03 | [Alembic upgrade head](../../Screenshot/01_Setup_Database/03_alembic_upgrade_head.png) |
| 04 | [Alembic history & current](../../Screenshot/01_Setup_Database/04_alembic_history_current.png) |
| 05 | [Seeding data awal](../../Screenshot/01_Setup_Database/05_seeding_data_awal.png) |
| 06 | [Daftar tabel](../../Screenshot/01_Setup_Database/06_cek_tabel_psql.png) |
| 07 | [Struktur tabel buku (foreign key)](../../Screenshot/01_Setup_Database/07_struktur_tabel_buku_foreign_key.png) |
| 08 | [Data awal buku JOIN penulis](../../Screenshot/01_Setup_Database/08_data_awal_join.png) |
| 09 | [pserve berjalan](../../Screenshot/01_Setup_Database/09_pserve_running.png) |
| 10 | [GET / status layanan](../../Screenshot/01_Setup_Database/10_GET_root_status.png) |

**02 – Endpoint Penulis**

![GET detail penulis dengan buku](../../Screenshot/02_Endpoint_Penulis/03_GET_detail_penulis_dengan_buku.png)

| No | Keterangan |
|----|------------|
| 01 | [GET semua penulis](../../Screenshot/02_Endpoint_Penulis/01_GET_semua_penulis.png) |
| 02 | [GET cari penulis](../../Screenshot/02_Endpoint_Penulis/02_GET_cari_penulis.png) |
| 03 | [GET detail penulis + buku](../../Screenshot/02_Endpoint_Penulis/03_GET_detail_penulis_dengan_buku.png) |
| 04 | [GET buku milik penulis](../../Screenshot/02_Endpoint_Penulis/04_GET_buku_milik_penulis.png) |
| 05 | [GET penulis tidak ada (404)](../../Screenshot/02_Endpoint_Penulis/05_GET_penulis_tidak_ada_404.png) |
| 06 | [POST tambah penulis (201)](../../Screenshot/02_Endpoint_Penulis/06_POST_tambah_penulis.png) |
| 07 | [POST tidak valid (400)](../../Screenshot/02_Endpoint_Penulis/07_POST_penulis_tidak_valid_400.png) |
| 08 | [POST email duplikat (409)](../../Screenshot/02_Endpoint_Penulis/08_POST_email_duplikat_409.png) |
| 09 | [PUT update penulis](../../Screenshot/02_Endpoint_Penulis/09_PUT_update_penulis.png) |
| 10 | [PUT email tidak valid (400)](../../Screenshot/02_Endpoint_Penulis/10_PUT_email_tidak_valid_400.png) |
| 11 | [DELETE penulis yang masih punya buku (409)](../../Screenshot/02_Endpoint_Penulis/11_DELETE_penulis_masih_punya_buku_409.png) |
| 12 | [DELETE penulis (204)](../../Screenshot/02_Endpoint_Penulis/12_DELETE_penulis.png) |
| 13 | [GET penulis terhapus (404)](../../Screenshot/02_Endpoint_Penulis/13_GET_penulis_terhapus_404.png) |

**03 – Endpoint Buku**

![POST tambah buku](../../Screenshot/03_Endpoint_Buku/05_POST_tambah_buku.png)

| No | Keterangan |
|----|------------|
| 01 | [GET semua buku](../../Screenshot/03_Endpoint_Buku/01_GET_semua_buku.png) |
| 02 | [GET filter penulis_id](../../Screenshot/03_Endpoint_Buku/02_GET_buku_filter_penulis.png) |
| 03 | [GET detail buku](../../Screenshot/03_Endpoint_Buku/03_GET_detail_buku.png) |
| 04 | [GET buku tidak ada (404)](../../Screenshot/03_Endpoint_Buku/04_GET_buku_tidak_ada_404.png) |
| 05 | [POST tambah buku (201)](../../Screenshot/03_Endpoint_Buku/05_POST_tambah_buku.png) |
| 06 | [POST tidak valid (400)](../../Screenshot/03_Endpoint_Buku/06_POST_buku_tidak_valid_400.png) |
| 07 | [POST penulis tidak ada (404)](../../Screenshot/03_Endpoint_Buku/07_POST_penulis_tidak_ada_404.png) |
| 08 | [POST ISBN duplikat (409)](../../Screenshot/03_Endpoint_Buku/08_POST_isbn_duplikat_409.png) |
| 09 | [PUT update buku](../../Screenshot/03_Endpoint_Buku/09_PUT_update_buku.png) |
| 10 | [PUT stok negatif (400)](../../Screenshot/03_Endpoint_Buku/10_PUT_stok_negatif_400.png) |
| 11 | [DELETE buku (204)](../../Screenshot/03_Endpoint_Buku/11_DELETE_buku.png) |
| 12 | [GET buku terhapus (404)](../../Screenshot/03_Endpoint_Buku/12_GET_buku_terhapus_404.png) |
| 13 | [OPTIONS preflight CORS](../../Screenshot/03_Endpoint_Buku/13_OPTIONS_preflight_CORS.png) |

**04 – Pengujian**

![pytest](../../Screenshot/04_Pengujian/01_pytest_semua_test.png)

## Catatan

- SQLAlchemy 2.1 memakai driver `psycopg` (v3) secara default untuk `postgresql://`. Proyek ini
  memakai `psycopg2-binary` sesuai modul, jadi `get_database_url()` memakai `postgresql+psycopg2`.
- `venv/`, `.env`, `__pycache__/`, dan `node_modules/` sudah terdaftar di `.gitignore`.
- Bagian bonus (frontend React) tidak dikerjakan.
