import argparse
import datetime
import sys

from pyramid.paster import bootstrap, setup_logging
from sqlalchemy.exc import OperationalError

from .. import models


def setup_models(dbsession):
    """
    Add or update models / fixtures in the database.

    Data hanya ditambahkan jika belum ada, sehingga script ini aman
    dijalankan lebih dari sekali.
    """
    if not dbsession.query(models.MyModel).filter_by(name='one').first():
        dbsession.add(models.mymodel.MyModel(name='one', value=1))

    # Data awal mahasiswa
    mahasiswas = [
        models.Mahasiswa(
            nim='12345',
            nama='Budi Santoso',
            jurusan='Teknik Informatika',
            tanggal_lahir=datetime.date(2000, 5, 15),
            alamat='Jl. Merdeka No. 123, Bandung',
        ),
        models.Mahasiswa(
            nim='54321',
            nama='Siti Aminah',
            jurusan='Sistem Informasi',
            tanggal_lahir=datetime.date(2001, 8, 22),
            alamat='Jl. Pahlawan No. 45, Jakarta',
        ),
    ]
    for mhs in mahasiswas:
        if not dbsession.query(models.Mahasiswa).filter_by(
                nim=mhs.nim).first():
            dbsession.add(mhs)

    # Data awal matakuliah (minimal 3)
    matakuliahs = [
        models.Matakuliah(kode_mk='IF2110',
                          nama_mk='Algoritma dan Struktur Data',
                          sks=3, semester=3),
        models.Matakuliah(kode_mk='IF3140', nama_mk='Basis Data',
                          sks=3, semester=5),
        models.Matakuliah(kode_mk='IF3028', nama_mk='Pemrograman Web',
                          sks=3, semester=5),
        models.Matakuliah(kode_mk='IF2130', nama_mk='Sistem Operasi',
                          sks=4, semester=3),
    ]
    for mk in matakuliahs:
        if not dbsession.query(models.Matakuliah).filter_by(
                kode_mk=mk.kode_mk).first():
            dbsession.add(mk)


def parse_args(argv):
    parser = argparse.ArgumentParser()
    parser.add_argument(
        'config_uri',
        help='Configuration file, e.g., development.ini',
    )
    return parser.parse_args(argv[1:])


def main(argv=sys.argv):
    args = parse_args(argv)
    setup_logging(args.config_uri)
    env = bootstrap(args.config_uri)

    try:
        with env['request'].tm:
            dbsession = env['request'].dbsession
            setup_models(dbsession)
    except OperationalError:
        print('''
Pyramid is having a problem using your SQL database.  The problem
might be caused by one of the following things:

1.  You may need to initialize your database tables with `alembic`.
    Check your README.txt for description and try to run it.

2.  Your database server may not be running.  Check that the
    database server referred to by the "sqlalchemy.url" setting in
    your "development.ini" file is running.
            ''')


if __name__ == "__main__":
    main()
