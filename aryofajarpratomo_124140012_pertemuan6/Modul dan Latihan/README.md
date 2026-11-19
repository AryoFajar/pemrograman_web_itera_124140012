# Modul dan Latihan – Pertemuan 6 (Pyramid Framework)

Folder ini berisi kode praktikum yang mengikuti modul Pertemuan 6 tahap demi tahap: CRUD **Mahasiswa** dengan Pyramid, SQLAlchemy, Alembic, dan PostgreSQL.

Isinya terpisah dari folder `Tugas` (Manajemen Matakuliah).

## Isi Folder

```text
pyramid_mahasiswa/                      # proyek hasil cookiecutter pyramid-cookiecutter-alchemy
├── development.ini                     # sqlalchemy.url -> PostgreSQL
├── production.ini
├── setup.py
└── pyramid_mahasiswa/
    ├── routes.py                       # Tahap 7: route /api/mahasiswa + request_method
    ├── alembic/versions/
    │   └── 20261119_create_mahasiswa_table.py   # migrasi tabel mahasiswa
    ├── models/
    │   ├── __init__.py                 # import Mahasiswa
    │   └── mahasiswa.py                # model Mahasiswa + to_dict()
    ├── scripts/initialize_db.py        # seed: Budi Santoso & Siti Aminah
    └── views/mahasiswa.py              # Tahap 6: view CRUD mahasiswa
```

## Tahapan Modul

| Tahap | Kegiatan | File |
|---|---|---|
| 0 | Cek `python3 --version` dan `psql --version` | – |
| 1 | Buat venv, install `cookiecutter`, `pyramid`, `pyramid_debugtoolbar`, `waitress`, `pyramid_jinja2` | – |
| 2 | `cookiecutter gh:Pylons/pyramid-cookiecutter-alchemy` (project_name: `pyramid_mahasiswa`, template: jinja2), lalu `pip install -e ".[testing]"` | seluruh proyek |
| 3 | Buat database `pyramid_mahasiswa` dan user `pyramid_user`, install `psycopg2-binary`, atur `sqlalchemy.url` | `development.ini` |
| 4 | Buat model `Mahasiswa` dan daftarkan di `models/__init__.py` | `models/mahasiswa.py` |
| 5 | Seed data, lalu migrasi Alembic (`revision --autogenerate`, `upgrade head`) | `scripts/initialize_db.py`, `alembic/versions/` |
| 6 | View CRUD dengan `@view_config(renderer='json')` | `views/mahasiswa.py` |
| 7 | Route dengan predicate `request_method` | `routes.py` |
| 8 | `pserve development.ini --reload`, lalu uji dengan cURL | – |

## Cara Menjalankan

```bash
cd pyramid_mahasiswa
python3 -m venv venv
source venv/bin/activate            # Windows: venv\Scripts\activate.bat
pip install --upgrade pip setuptools
pip install psycopg2-binary
pip install -e ".[testing]"

alembic -c development.ini upgrade head
python -m pyramid_mahasiswa.scripts.initialize_db development.ini
pserve development.ini --reload
```

## Catatan Perbaikan dari Modul

- **Driver database:** `sqlalchemy.url` ditulis sebagai `postgresql+psycopg2://...`. SQLAlchemy 2.1 ke atas memakai driver `psycopg` (v3) secara default, sehingga `postgresql://` saja akan error `No module named 'psycopg'` walaupun `psycopg2-binary` sudah terpasang.
- **Seeding dengan `python -m`:** blok `if __name__ == "__main__": main()` ditambahkan di `scripts/initialize_db.py`. Tanpa blok itu, perintah `python -m pyramid_mahasiswa.scripts.initialize_db development.ini` selesai tanpa error tetapi tidak memasukkan data apa pun.
- **Nama file migrasi:** `file_template` di `development.ini` diubah ke `%%(year)d%%(month).2d%%(day).2d_%%(slug)s` agar nama file migrasi mengikuti format tugas (misalnya `20261119_create_mahasiswa_table.py`).

## Hasil Uji Endpoint Mahasiswa

| Endpoint | Hasil |
|---|---|
| `GET /api/mahasiswa` | 200, berisi 2 data hasil seeding |
| `GET /api/mahasiswa/1` | 200 |
| `POST /api/mahasiswa` (Ahmad Fadli) | 200, `id: 3` |
| `POST /api/mahasiswa` tanpa `nim` | 400, `Field nim wajib diisi` |
| `PUT /api/mahasiswa/1` | 200, jurusan & alamat berubah |
| `DELETE /api/mahasiswa/3` | 200 |
| `GET /api/mahasiswa/3` | 404, `Mahasiswa tidak ditemukan` |
