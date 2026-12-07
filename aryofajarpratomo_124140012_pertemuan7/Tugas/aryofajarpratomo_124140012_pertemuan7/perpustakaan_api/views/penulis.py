from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.buku import BukuSchema
from ..schemas.penulis import (
    PenulisCreateSchema,
    PenulisDetailSchema,
    PenulisSchema,
    PenulisUpdateSchema,
)
from ..services.buku import BukuService
from ..services.penulis import PenulisService
from .utils import load_json


@view_config(route_name='api_v1.penulis_list', request_method='GET', renderer='json')
def list_penulis(request):
    """GET /api/v1/penulis?nama=... : semua penulis."""
    penulis = PenulisService.get_all(request.dbsession, request.params.get('nama'))
    return PenulisSchema(many=True).dump(penulis)


@view_config(route_name='api_v1.penulis_list', request_method='POST', renderer='json')
def create_penulis(request):
    """POST /api/v1/penulis : tambah penulis."""
    data = load_json(request, PenulisCreateSchema())
    penulis = PenulisService.create(request.dbsession, data)
    request.response.status = 201
    return PenulisDetailSchema().dump(penulis)


@view_config(route_name='api_v1.penulis', request_method='GET', renderer='json')
def get_penulis(request):
    """GET /api/v1/penulis/{id} : detail penulis + daftar bukunya."""
    penulis = PenulisService.get_by_id(request.dbsession, int(request.matchdict['id']))
    return PenulisDetailSchema().dump(penulis)


@view_config(route_name='api_v1.penulis', request_method='PUT', renderer='json')
def update_penulis(request):
    """PUT /api/v1/penulis/{id} : ubah data penulis (parsial)."""
    penulis = PenulisService.get_by_id(request.dbsession, int(request.matchdict['id']))
    data = load_json(request, PenulisUpdateSchema())
    penulis = PenulisService.update(request.dbsession, penulis, data)
    return PenulisDetailSchema().dump(penulis)


@view_config(route_name='api_v1.penulis', request_method='DELETE')
def delete_penulis(request):
    """DELETE /api/v1/penulis/{id} : hapus penulis yang tidak punya buku."""
    penulis = PenulisService.get_by_id(request.dbsession, int(request.matchdict['id']))
    PenulisService.delete(request.dbsession, penulis)
    return HTTPNoContent()


@view_config(route_name='api_v1.penulis_buku', request_method='GET', renderer='json')
def list_buku_penulis(request):
    """GET /api/v1/penulis/{id}/buku : semua buku milik satu penulis."""
    penulis = PenulisService.get_by_id(request.dbsession, int(request.matchdict['id']))
    buku = BukuService.get_all(request.dbsession, penulis_id=penulis.id)
    return BukuSchema(many=True).dump(buku)
