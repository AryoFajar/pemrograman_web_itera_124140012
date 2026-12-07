"""Pengujian endpoint /api/v1/buku beserta relasinya ke penulis."""
import pytest


@pytest.fixture
def penulis(testapp):
    return testapp.post_json(
        '/api/v1/penulis', {'nama': 'Tere Liye', 'email': 'tere@contoh.id'}, status=201
    ).json


def data_buku(penulis_id, **override):
    data = {
        'judul': 'Hujan', 'isbn': '978-602-03-2478-4',
        'tahun_terbit': 2016, 'stok': 10, 'penulis_id': penulis_id,
    }
    data.update(override)
    return data


def test_create_buku_dan_relasi_penulis(testapp, penulis):
    buku = testapp.post_json('/api/v1/buku', data_buku(penulis['id']), status=201).json
    assert buku['penulis'] == {'id': penulis['id'], 'nama': 'Tere Liye'}

    detail_penulis = testapp.get(f"/api/v1/penulis/{penulis['id']}").json
    assert detail_penulis['jumlah_buku'] == 1
    assert detail_penulis['buku'][0]['judul'] == 'Hujan'

    daftar = testapp.get(f"/api/v1/penulis/{penulis['id']}/buku", status=200).json
    assert [b['id'] for b in daftar] == [buku['id']]


def test_list_buku_filter_penulis(testapp, penulis):
    lain = testapp.post_json(
        '/api/v1/penulis', {'nama': 'Lain', 'email': 'lain@contoh.id'}, status=201
    ).json
    testapp.post_json('/api/v1/buku', data_buku(penulis['id']), status=201)
    testapp.post_json(
        '/api/v1/buku', data_buku(lain['id'], judul='Buku Lain', isbn='9786020000002'),
        status=201,
    )

    assert len(testapp.get('/api/v1/buku').json) == 2
    hasil = testapp.get('/api/v1/buku', {'penulis_id': penulis['id']}).json
    assert [b['judul'] for b in hasil] == ['Hujan']


def test_create_buku_validasi_gagal(testapp, penulis):
    res = testapp.post_json('/api/v1/buku', data_buku(
        penulis['id'], isbn='123', tahun_terbit=3000, stok=-1,
    ), status=400)
    assert set(res.json['errors']) == {'isbn', 'tahun_terbit', 'stok'}


def test_create_buku_penulis_tidak_ada(testapp):
    res = testapp.post_json('/api/v1/buku', data_buku(999), status=404)
    assert 'penulis_id' in res.json['errors']


def test_create_buku_isbn_duplikat(testapp, penulis):
    testapp.post_json('/api/v1/buku', data_buku(penulis['id']), status=201)
    res = testapp.post_json('/api/v1/buku', data_buku(penulis['id']), status=409)
    assert 'isbn' in res.json['errors']


def test_update_dan_hapus_buku(testapp, penulis):
    buku = testapp.post_json('/api/v1/buku', data_buku(penulis['id']), status=201).json
    url = f"/api/v1/buku/{buku['id']}"

    res = testapp.put_json(url, {'stok': 3, 'judul': 'Hujan (Cetakan 2)'}, status=200)
    assert res.json['stok'] == 3
    assert res.json['isbn'] == buku['isbn']

    testapp.delete(url, status=204)
    testapp.get(url, status=404)
