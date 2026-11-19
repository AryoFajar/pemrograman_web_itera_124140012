from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import view_config
from sqlalchemy.exc import IntegrityError

from ..models import Matakuliah

REQUIRED_FIELDS = ('kode_mk', 'nama_mk', 'sks', 'semester')
TEXT_FIELDS = ('kode_mk', 'nama_mk')
INT_FIELDS = ('sks', 'semester')


def _get_json(request):
    """Ambil body JSON; kembalikan None jika body bukan JSON object."""
    try:
        data = request.json_body
    except ValueError:
        return None
    return data if isinstance(data, dict) else None


def _validate(data, partial=False):
    """Validasi field matakuliah.

    Mengembalikan pesan error (str) atau None jika data valid.
    Jika ``partial`` bernilai True (untuk PUT), field yang tidak dikirim
    tidak dianggap error.
    """
    if not partial:
        missing = [f for f in REQUIRED_FIELDS if data.get(f) in (None, '')]
        if missing:
            return 'Field wajib belum diisi: ' + ', '.join(missing)

    for field in TEXT_FIELDS:
        if field in data:
            value = data[field]
            if not isinstance(value, str) or not value.strip():
                return (f'Field {field} harus berupa teks '
                        'dan tidak boleh kosong')

    for field in INT_FIELDS:
        if field in data:
            value = data[field]
            # bool adalah turunan int di Python, jadi ditolak secara eksplisit
            if isinstance(value, bool) or not isinstance(value, int):
                return f'Field {field} harus berupa bilangan bulat'
            if value <= 0:
                return f'Field {field} harus lebih dari 0'

    return None


def _find(request):
    """Cari matakuliah berdasarkan id pada URL."""
    try:
        mk_id = int(request.matchdict['id'])
    except ValueError:
        return None
    return request.dbsession.query(Matakuliah).filter_by(id=mk_id).first()


def _not_found(request):
    return HTTPNotFound(json_body={
        'error': f"Matakuliah dengan id {request.matchdict['id']} "
                 'tidak ditemukan',
    })


@view_config(route_name='matakuliah_list', request_method='GET',
             renderer='json')
def matakuliah_list(request):
    """GET /api/matakuliah - menampilkan semua matakuliah."""
    matakuliahs = (
        request.dbsession.query(Matakuliah).order_by(Matakuliah.id).all()
    )
    return {'matakuliahs': [mk.to_dict() for mk in matakuliahs]}


@view_config(route_name='matakuliah_detail', request_method='GET',
             renderer='json')
def matakuliah_detail(request):
    """GET /api/matakuliah/{id} - menampilkan detail satu matakuliah."""
    matakuliah = _find(request)
    if matakuliah is None:
        return _not_found(request)
    return {'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_add', request_method='POST',
             renderer='json')
def matakuliah_add(request):
    """POST /api/matakuliah - menambahkan matakuliah baru."""
    data = _get_json(request)
    if data is None:
        return HTTPBadRequest(json_body={'error': 'Body harus berupa JSON'})

    error = _validate(data)
    if error:
        return HTTPBadRequest(json_body={'error': error})

    dbsession = request.dbsession
    kode_mk = data['kode_mk'].strip()
    if dbsession.query(Matakuliah).filter_by(kode_mk=kode_mk).first():
        return HTTPBadRequest(
            json_body={'error': f'Kode matakuliah {kode_mk} sudah terdaftar'}
        )

    matakuliah = Matakuliah(
        kode_mk=kode_mk,
        nama_mk=data['nama_mk'].strip(),
        sks=data['sks'],
        semester=data['semester'],
    )
    try:
        dbsession.add(matakuliah)
        dbsession.flush()
    except IntegrityError as e:
        request.tm.doom()
        return HTTPBadRequest(json_body={'error': str(e.orig)})

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_update', request_method='PUT',
             renderer='json')
def matakuliah_update(request):
    """PUT /api/matakuliah/{id} - mengubah data matakuliah."""
    matakuliah = _find(request)
    if matakuliah is None:
        return _not_found(request)

    data = _get_json(request)
    if data is None:
        return HTTPBadRequest(json_body={'error': 'Body harus berupa JSON'})

    updates = {f: data[f] for f in REQUIRED_FIELDS if f in data}
    if not updates:
        return HTTPBadRequest(json_body={
            'error': 'Tidak ada field yang diubah. Field yang tersedia: '
                     + ', '.join(REQUIRED_FIELDS),
        })

    error = _validate(updates, partial=True)
    if error:
        return HTTPBadRequest(json_body={'error': error})

    dbsession = request.dbsession
    if 'kode_mk' in updates:
        kode_mk = updates['kode_mk'].strip()
        duplikat = (
            dbsession.query(Matakuliah)
            .filter(Matakuliah.kode_mk == kode_mk,
                    Matakuliah.id != matakuliah.id)
            .first()
        )
        if duplikat:
            return HTTPBadRequest(json_body={
                'error': f'Kode matakuliah {kode_mk} sudah terdaftar',
            })
        updates['kode_mk'] = kode_mk
    if 'nama_mk' in updates:
        updates['nama_mk'] = updates['nama_mk'].strip()

    for field, value in updates.items():
        setattr(matakuliah, field, value)

    try:
        dbsession.flush()
    except IntegrityError as e:
        request.tm.doom()
        return HTTPBadRequest(json_body={'error': str(e.orig)})

    return {'success': True, 'matakuliah': matakuliah.to_dict()}


@view_config(route_name='matakuliah_delete', request_method='DELETE',
             renderer='json')
def matakuliah_delete(request):
    """DELETE /api/matakuliah/{id} - menghapus matakuliah."""
    matakuliah = _find(request)
    if matakuliah is None:
        return _not_found(request)

    request.dbsession.delete(matakuliah)
    return {
        'success': True,
        'message': f'Matakuliah {matakuliah.kode_mk} - {matakuliah.nama_mk} '
                   'berhasil dihapus',
    }
