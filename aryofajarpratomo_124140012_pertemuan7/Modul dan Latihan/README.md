# Modul dan Latihan – Pertemuan 7 (ProductsAPI)

Folder ini berisi hasil hands-on mengikuti **Langkah 1 – Langkah 8** pada modul Pertemuan 7
(Basis Data: SQLAlchemy, Alembic & Pyramid). Proyeknya adalah REST API manajemen produk
`ProductsAPI` dengan satu model `Product`.

> Tugas praktikum (2 model berelasi) ada di folder [`../Tugas`](../Tugas), terpisah dari folder ini.

## Isi folder

```text
Modul dan Latihan/
└── products_api/                 # hasil cookiecutter (project_name: ProductsAPI)
    ├── .env.example              # contoh konfigurasi database (salin jadi .env)
    ├── development.ini / production.ini / testing.ini
    ├── pyproject.toml
    ├── products_api/
    │   ├── __init__.py           # Langkah 2: URL DB dari .env + CORS
    │   ├── alembic/              # Langkah 2 & 4: env.py + file migrasi
    │   ├── models/               # Langkah 3: meta.py, base.py, product.py
    │   ├── schemas/product.py    # Langkah 5: Marshmallow
    │   ├── services/product.py   # Langkah 6: ProductService (soft delete)
    │   ├── views/                # Langkah 7: product.py, cors.py, default.py
    │   ├── routes.py             # Langkah 7: /api/v1/products
    │   └── scripts/initialize_db.py  # Langkah 4: seeding
    └── tests/test_products.py    # Langkah 8: unit test model
```

## Cara menjalankan

```powershell
# dari folder aryofajarpratomo_124140012_pertemuan7
python -m venv venv
.\venv\Scripts\Activate.ps1
cd "Modul dan Latihan\products_api"
pip install -e ".[testing]"
pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"

copy .env.example .env          # sesuaikan user/password/port PostgreSQL
# buat database: CREATE DATABASE products_api_db;

alembic -c development.ini upgrade head
python -m products_api.scripts.initialize_db
pserve development.ini          # http://localhost:6543/api/v1/products
pytest tests/test_products.py
```

## Catatan penyesuaian

- SQLAlchemy 2.1 memakai driver `psycopg` (v3) secara default untuk `postgresql://`. Karena modul
  memakai `psycopg2-binary`, `get_database_url()` memakai `drivername='postgresql+psycopg2'`.
- File contoh cookiecutter (`models/mymodel.py`, `tests/test_views.py`, `tests/test_functional.py`)
  sudah dihapus dan `views/default.py` mengembalikan `{"status": "ok", "service": "ProductsAPI"}`.
