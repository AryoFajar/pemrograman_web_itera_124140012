# Pertemuan 6 – Pyramid Framework: Manajemen Matakuliah

## Identitas Mahasiswa

| | |
|---|---|
| **Nama Lengkap** | Aryo Fajar Pratomo |
| **NIM** | 124140012 |
| **Kelas** | RA |
| **Mata Kuliah** | Pengembangan Aplikasi Web (Praktikum) |

## Deskripsi Singkat

Proyek ini adalah RESTful API yang dibangun dengan **Pyramid Framework**, **SQLAlchemy** (ORM), **Alembic** (migrasi), dan **PostgreSQL**. API ini punya dua resource:

1. **Mahasiswa** (dari modul praktikum): `nim`, `nama`, `jurusan`, `tanggal_lahir`, `alamat`
2. **Matakuliah** (tugas): `kode_mk`, `nama_mk`, `sks`, `semester`

Semua endpoint mengembalikan JSON (`renderer='json'`). Setiap route memakai predicate `request_method`, sehingga URL yang sama (misalnya `/api/matakuliah/{id}`) bisa dipakai untuk GET, PUT, dan DELETE.

### Endpoint API

#### Mahasiswa

| Method | Endpoint | Keterangan | Status |
|---|---|---|---|
| GET | `/api/mahasiswa` | Menampilkan semua mahasiswa | 200 |
| GET | `/api/mahasiswa/{id}` | Detail satu mahasiswa | 200 / 404 |
| POST | `/api/mahasiswa` | Menambahkan mahasiswa | 200 / 400 |
| PUT | `/api/mahasiswa/{id}` | Mengubah data mahasiswa | 200 / 400 / 404 |
| DELETE | `/api/mahasiswa/{id}` | Menghapus mahasiswa | 200 / 404 |

#### Matakuliah

| Method | Endpoint | Keterangan | Status |
|---|---|---|---|
| GET | `/api/matakuliah` | Menampilkan semua matakuliah | 200 |
| GET | `/api/matakuliah/{id}` | Detail satu matakuliah | 200 / 404 |
| POST | `/api/matakuliah` | Menambahkan matakuliah | 200 / 400 |
| PUT | `/api/matakuliah/{id}` | Mengubah data matakuliah | 200 / 400 / 404 |
| DELETE | `/api/matakuliah/{id}` | Menghapus matakuliah | 200 / 404 |

### Model Matakuliah

| Field | Tipe | Keterangan |
|---|---|---|
| `id` | Integer | Primary key, autoincrement |
| `kode_mk` | Text | Unique, not null (contoh: IF2110) |
| `nama_mk` | Text | Not null (contoh: Basis Data) |
| `sks` | Integer | Not null, harus > 0 |
| `semester` | Integer | Not null, harus > 0 |

### Validasi Matakuliah

- **POST** wajib mengirim `kode_mk`, `nama_mk`, `sks`, dan `semester`. Jika ada yang kurang, API membalas **400**.
- `sks` dan `semester` harus bilangan bulat **lebih dari 0**. Nilai 0, negatif, atau bukan angka ditolak dengan **400**. Aturan ini juga dijaga di database lewat `CHECK (sks > 0)` dan `CHECK (semester > 0)`.
- `kode_mk` tidak boleh sama dengan yang sudah terdaftar (**400**).
- **PUT** boleh mengirim sebagian field saja (partial update), dengan validasi yang sama.
- `id` yang tidak ada di database menghasilkan **404**.

## Struktur Proyek

```text
aryofajarpratomo_124140012_pertemuan6/
├── development.ini
├── production.ini
├── setup.py
├── README.md
├── .gitignore
├── screenshots/                 # screenshot hasil testing (lihat bagian Testing)
└── pyramid_mahasiswa/
    ├── __init__.py
    ├── routes.py
    ├── alembic/
    │   ├── env.py
    │   └── versions/
    │       ├── 20261119_create_mahasiswa_table.py
    │       └── 20261119_create_matakuliah_table.py
    ├── models/
    │   ├── __init__.py
    │   ├── meta.py
    │   ├── mahasiswa.py
    │   └── matakuliah.py
    ├── scripts/
    │   ├── __init__.py
    │   └── initialize_db.py
    └── views/
        ├── __init__.py
        ├── default.py
        ├── mahasiswa.py
        └── matakuliah.py
```

## Cara Instalasi dan Menjalankan

### 1. Siapkan database PostgreSQL

```sql
-- jalankan di psql sebagai user postgres
CREATE USER pyramid_user WITH PASSWORD 'pyramid_pass';
CREATE DATABASE pyramid_mahasiswa OWNER pyramid_user;
GRANT ALL PRIVILEGES ON DATABASE pyramid_mahasiswa TO pyramid_user;
```

Koneksi database diatur di `development.ini`:

```ini
sqlalchemy.url = postgresql+psycopg2://pyramid_user:pyramid_pass@localhost:5432/pyramid_mahasiswa
```

> Catatan: dipakai `postgresql+psycopg2://` (bukan hanya `postgresql://`) karena SQLAlchemy versi 2.1 ke atas memakai driver `psycopg` (v3) secara default. Dengan menulis driver secara eksplisit, `psycopg2-binary` dari modul tetap bisa dipakai.

### 2. Buat virtual environment dan install dependensi

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows (CMD)
python -m venv venv
venv\Scripts\activate.bat

# Windows (PowerShell)
venv\Scripts\Activate.ps1
```

```bash
pip install --upgrade pip setuptools
pip install -e ".[testing]"
```

### 3. Jalankan migrasi Alembic

```bash
alembic -c development.ini upgrade head
```

Migrasi matakuliah dibuat dengan perintah:

```bash
alembic -c development.ini revision --autogenerate -m "create matakuliah table"
```

### 4. Isi data awal (seeding)

```bash
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
```

Perintah ini mengisi 2 data mahasiswa dan 4 data matakuliah (IF2110, IF3140, IF3028, IF2130). Script ini aman dijalankan ulang karena data yang sudah ada tidak ditambahkan lagi.

### 5. Jalankan server

```bash
pserve development.ini --reload
```

Server berjalan di `http://localhost:6543`.

## Testing

Pengujian dilakukan dengan **cURL**. Semua screenshot ada di folder [`screenshots/`](screenshots/) dan diurutkan sesuai alur pengujian.

### Contoh perintah cURL (Matakuliah)

```bash
# GET semua matakuliah
curl -X GET http://localhost:6543/api/matakuliah

# GET detail matakuliah
curl -X GET http://localhost:6543/api/matakuliah/2

# POST tambah matakuliah
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk": "IF3110", "nama_mk": "Pengembangan Aplikasi Web", "sks": 3, "semester": 5}'

# POST data tidak lengkap -> 400
curl -X POST http://localhost:6543/api/matakuliah \
  -H "Content-Type: application/json" \
  -d '{"kode_mk": "IF4000", "nama_mk": "Kecerdasan Buatan"}'

# PUT update matakuliah
curl -X PUT http://localhost:6543/api/matakuliah/5 \
  -H "Content-Type: application/json" \
  -d '{"nama_mk": "Pengembangan Aplikasi Web (PAW)", "sks": 4}'

# DELETE matakuliah
curl -X DELETE http://localhost:6543/api/matakuliah/4
```

Untuk Windows CMD, tanda kutip pada JSON perlu di-escape, contoh:

```cmd
curl -X POST http://localhost:6543/api/matakuliah -H "Content-Type: application/json" -d "{\"kode_mk\":\"IF3110\",\"nama_mk\":\"Pengembangan Aplikasi Web\",\"sks\":3,\"semester\":5}"
```

### 1. Setup Database

**1.1 Migrasi Alembic (`alembic upgrade head`)**

![Migrasi Alembic](screenshots/01_Setup_Database/01_alembic_upgrade_head.png)

**1.2 Riwayat migrasi**

![Riwayat migrasi](screenshots/01_Setup_Database/02_alembic_history.png)

**1.3 Seeding data awal**

![Seeding](screenshots/01_Setup_Database/03_initialize_db.png)

**1.4 Verifikasi tabel dan data di PostgreSQL**

![Cek tabel](screenshots/01_Setup_Database/04_cek_tabel_psql.png)

**1.5 Menjalankan server (`pserve`)**

![pserve](screenshots/01_Setup_Database/05_pserve_running.png)

### 2. Endpoint Mahasiswa

**2.1 GET semua mahasiswa (200)**

![GET semua mahasiswa](screenshots/02_Endpoint_Mahasiswa/01_GET_semua_mahasiswa.png)

**2.2 GET detail mahasiswa (200)**

![GET detail mahasiswa](screenshots/02_Endpoint_Mahasiswa/02_GET_detail_mahasiswa.png)

**2.3 POST tambah mahasiswa (200)**

![POST mahasiswa](screenshots/02_Endpoint_Mahasiswa/03_POST_tambah_mahasiswa.png)

**2.4 POST mahasiswa tanpa NIM (400)**

![POST mahasiswa 400](screenshots/02_Endpoint_Mahasiswa/04_POST_mahasiswa_tanpa_nim_400.png)

**2.5 PUT update mahasiswa (200)**

![PUT mahasiswa](screenshots/02_Endpoint_Mahasiswa/05_PUT_update_mahasiswa.png)

**2.6 DELETE mahasiswa (200)**

![DELETE mahasiswa](screenshots/02_Endpoint_Mahasiswa/06_DELETE_mahasiswa.png)

**2.7 GET mahasiswa yang sudah dihapus (404)**

![GET mahasiswa 404](screenshots/02_Endpoint_Mahasiswa/07_GET_mahasiswa_terhapus_404.png)

### 3. Endpoint Matakuliah

**3.1 GET semua matakuliah (200)**

![GET semua matakuliah](screenshots/03_Endpoint_Matakuliah/01_GET_semua_matakuliah.png)

**3.2 GET detail matakuliah (200)**

![GET detail matakuliah](screenshots/03_Endpoint_Matakuliah/02_GET_detail_matakuliah.png)

**3.3 GET matakuliah yang tidak ada (404)**

![GET matakuliah 404](screenshots/03_Endpoint_Matakuliah/03_GET_matakuliah_tidak_ada_404.png)

**3.4 POST tambah matakuliah (200)**

![POST matakuliah](screenshots/03_Endpoint_Matakuliah/04_POST_tambah_matakuliah.png)

**3.5 POST data tidak lengkap (400)**

![POST tidak lengkap](screenshots/03_Endpoint_Matakuliah/05_POST_data_tidak_lengkap_400.png)

**3.6 POST sks bernilai 0 (400)**

![POST sks tidak valid](screenshots/03_Endpoint_Matakuliah/06_POST_sks_tidak_valid_400.png)

**3.7 POST kode_mk duplikat (400)**

![POST duplikat](screenshots/03_Endpoint_Matakuliah/07_POST_kode_mk_duplikat_400.png)

**3.8 PUT update matakuliah (200)**

![PUT matakuliah](screenshots/03_Endpoint_Matakuliah/08_PUT_update_matakuliah.png)

**3.9 PUT semester negatif (400)**

![PUT semester negatif](screenshots/03_Endpoint_Matakuliah/09_PUT_semester_negatif_400.png)

**3.10 PUT matakuliah yang tidak ada (404)**

![PUT matakuliah 404](screenshots/03_Endpoint_Matakuliah/10_PUT_matakuliah_tidak_ada_404.png)

**3.11 DELETE matakuliah (200)**

![DELETE matakuliah](screenshots/03_Endpoint_Matakuliah/11_DELETE_matakuliah.png)

**3.12 DELETE matakuliah yang sudah dihapus (404)**

![DELETE matakuliah 404](screenshots/03_Endpoint_Matakuliah/12_DELETE_matakuliah_tidak_ada_404.png)

**3.13 GET semua matakuliah setelah perubahan (200)**

![GET akhir](screenshots/03_Endpoint_Matakuliah/13_GET_semua_matakuliah_akhir.png)

## Code Style

Kode sudah dicek dengan `flake8` (PEP 8) tanpa peringatan:

```bash
pip install flake8
flake8 pyramid_mahasiswa setup.py
```
