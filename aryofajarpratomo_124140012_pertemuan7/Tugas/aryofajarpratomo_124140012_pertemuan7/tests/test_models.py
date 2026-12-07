"""Unit test model & relasi Penulis (1) -- (N) Buku."""
from perpustakaan_api.models import Buku, Penulis


def test_relasi_penulis_buku(dbsession):
    penulis = Penulis(nama='Penulis Uji', email='uji@contoh.id')
    dbsession.add(penulis)
    dbsession.flush()

    buku = Buku(judul='Buku Uji', isbn='9786020000001', tahun_terbit=2020, penulis=penulis)
    dbsession.add(buku)
    dbsession.flush()

    assert penulis.id is not None and buku.id is not None
    assert buku.penulis_id == penulis.id
    assert penulis.buku == [buku]
    assert penulis.jumlah_buku == 1
    assert buku.stok == 0
    assert buku.created_at is not None
