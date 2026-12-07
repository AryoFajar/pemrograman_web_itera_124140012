"""Seeding data awal penulis & buku (idempoten)."""
import transaction
from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config

from ..models import get_database_url, get_session_factory, get_tm_session
from ..models.buku import Buku
from ..models.penulis import Penulis

SEED = [
    {
        'penulis': dict(
            nama='Andrea Hirata', email='andrea.hirata@contoh.id', negara='Indonesia',
            biografi='Penulis tetralogi Laskar Pelangi asal Belitung.',
        ),
        'buku': [
            dict(judul='Laskar Pelangi', isbn='979-3062-79-7', tahun_terbit=2005, stok=12),
            dict(judul='Sang Pemimpi', isbn='979-3062-92-4', tahun_terbit=2006, stok=8),
        ],
    },
    {
        'penulis': dict(
            nama='Pramoedya Ananta Toer', email='pramoedya@contoh.id', negara='Indonesia',
            biografi='Sastrawan penulis Tetralogi Buru.',
        ),
        'buku': [
            dict(judul='Bumi Manusia', isbn='979-97312-3-2', tahun_terbit=1980, stok=5),
            dict(judul='Anak Semua Bangsa', isbn='979-97312-4-0', tahun_terbit=1981, stok=4),
        ],
    },
    {
        'penulis': dict(
            nama='Tere Liye', email='tere.liye@contoh.id', negara='Indonesia',
            biografi='Penulis novel populer Indonesia.',
        ),
        'buku': [
            dict(judul='Hujan', isbn='978-602-03-2478-4', tahun_terbit=2016, stok=10),
        ],
    },
]


def main():
    config_uri = 'development.ini'
    setup_logging(config_uri)
    settings = get_appsettings(config_uri)
    settings['sqlalchemy.url'] = get_database_url()

    engine = engine_from_config(settings, 'sqlalchemy.')
    session_factory = get_session_factory(engine)

    penulis_baru = buku_baru = 0
    with transaction.manager:
        dbsession = get_tm_session(session_factory, transaction.manager)
        for item in SEED:
            penulis = dbsession.query(Penulis).filter_by(email=item['penulis']['email']).first()
            if penulis is None:
                penulis = Penulis(**item['penulis'])
                dbsession.add(penulis)
                dbsession.flush()
                penulis_baru += 1
            for data_buku in item['buku']:
                if not dbsession.query(Buku).filter_by(isbn=data_buku['isbn']).first():
                    dbsession.add(Buku(penulis_id=penulis.id, **data_buku))
                    buku_baru += 1

    print(f'Seeding selesai: {penulis_baru} penulis baru, {buku_baru} buku baru.')


if __name__ == '__main__':
    main()
