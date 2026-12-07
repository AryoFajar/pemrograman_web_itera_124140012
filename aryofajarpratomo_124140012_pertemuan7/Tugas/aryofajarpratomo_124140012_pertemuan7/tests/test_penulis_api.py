"""Pengujian endpoint /api/v1/penulis."""


def buat_penulis(testapp, **override):
    data = {'nama': 'Andrea Hirata', 'email': 'andrea@contoh.id', 'negara': 'Indonesia'}
    data.update(override)
    return testapp.post_json('/api/v1/penulis', data, status=201).json


def test_create_dan_list_penulis(testapp):
    penulis = buat_penulis(testapp)
    assert penulis['id'] > 0
    assert penulis['buku'] == []

    res = testapp.get('/api/v1/penulis', status=200)
    assert [p['email'] for p in res.json] == ['andrea@contoh.id']


def test_create_penulis_email_tidak_valid(testapp):
    res = testapp.post_json(
        '/api/v1/penulis', {'nama': 'X', 'email': 'bukan-email'}, status=400
    )
    assert 'email' in res.json['errors']
    assert 'nama' in res.json['errors']  # minimal 2 karakter


def test_create_penulis_email_duplikat(testapp):
    buat_penulis(testapp)
    res = testapp.post_json(
        '/api/v1/penulis', {'nama': 'Lain', 'email': 'andrea@contoh.id'}, status=409
    )
    assert res.json['errors']['email'] == ['Email penulis sudah terdaftar.']


def test_detail_update_penulis(testapp):
    penulis = buat_penulis(testapp)
    url = f"/api/v1/penulis/{penulis['id']}"

    res = testapp.put_json(url, {'negara': 'Malaysia'}, status=200)
    assert res.json['negara'] == 'Malaysia'
    assert res.json['nama'] == 'Andrea Hirata'

    assert testapp.get(url, status=200).json['negara'] == 'Malaysia'


def test_penulis_tidak_ditemukan(testapp):
    res = testapp.get('/api/v1/penulis/999', status=404)
    assert 'id' in res.json['errors']


def test_hapus_penulis_yang_masih_punya_buku_ditolak(testapp):
    penulis = buat_penulis(testapp)
    testapp.post_json('/api/v1/buku', {
        'judul': 'Laskar Pelangi', 'isbn': '979-3062-79-7',
        'tahun_terbit': 2005, 'penulis_id': penulis['id'],
    }, status=201)

    res = testapp.delete(f"/api/v1/penulis/{penulis['id']}", status=409)
    assert 'penulis' in res.json['errors']


def test_hapus_penulis_tanpa_buku(testapp):
    penulis = buat_penulis(testapp)
    testapp.delete(f"/api/v1/penulis/{penulis['id']}", status=204)
    testapp.get(f"/api/v1/penulis/{penulis['id']}", status=404)
