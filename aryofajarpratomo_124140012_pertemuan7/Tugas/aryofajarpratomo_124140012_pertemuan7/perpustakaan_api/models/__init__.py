import os

from dotenv import load_dotenv
from sqlalchemy import engine_from_config
from sqlalchemy.engine import URL
from sqlalchemy.orm import configure_mappers, sessionmaker
import zope.sqlalchemy

# Import semua model agar terdaftar di Base.metadata sebelum configure_mappers()
from .penulis import Penulis  # noqa: F401
from .buku import Buku  # noqa: F401

configure_mappers()


def get_database_url() -> str:
    """Bangun URL PostgreSQL dengan aman dari variabel .env."""
    load_dotenv()
    url = URL.create(
        # SQLAlchemy 2.1 memakai psycopg v3 secara default; proyek ini memakai psycopg2
        drivername='postgresql+psycopg2',
        username=os.getenv('DB_USER', 'postgres'),
        password=os.getenv('DB_PASSWORD', 'postgres'),
        host=os.getenv('DB_HOST', 'localhost'),
        port=int(os.getenv('DB_PORT', '5432')),
        database=os.getenv('DB_NAME', 'perpustakaan_api_db'),
    )
    return url.render_as_string(hide_password=False)


def get_engine(settings, prefix='sqlalchemy.'):
    return engine_from_config(settings, prefix)


def get_session_factory(engine):
    factory = sessionmaker()
    factory.configure(bind=engine)
    return factory


def get_tm_session(session_factory, transaction_manager):
    """Session SQLAlchemy yang dikelola transaction manager."""
    dbsession = session_factory()
    zope.sqlalchemy.register(dbsession, transaction_manager=transaction_manager)
    return dbsession


def includeme(config):
    """Inisialisasi model untuk aplikasi Pyramid."""
    settings = config.get_settings()
    settings['tm.manager_hook'] = 'pyramid_tm.explicit_manager'

    config.include('pyramid_tm')
    config.include('pyramid_retry')

    # Gunakan dbengine dari tests/conftest.py saat pytest berjalan
    engine = settings.get('dbengine') or get_engine(settings)
    session_factory = get_session_factory(engine)
    config.registry['dbsession_factory'] = session_factory

    def dbsession(request):
        # Saat pytest, testapp menyisipkan session bersama lewat environ
        session = request.environ.get('app.dbsession')
        if session is None:
            session = get_tm_session(session_factory, request.tm)
        return session

    config.add_request_method(dbsession, 'dbsession', reify=True)
