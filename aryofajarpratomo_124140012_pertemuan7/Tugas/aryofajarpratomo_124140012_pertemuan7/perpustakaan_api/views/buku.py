from pyramid.httpexceptions import HTTPNoContent
from pyramid.view import view_config

from ..schemas.buku import BukuCreateSchema, BukuSchema, BukuUpdateSchema
from ..services.buku import BukuService
from .utils import get_int_param, load_json


@view_config(route_name='api_v1.buku_list', request_method='GET', renderer='json')
def list_buku(request):
    """GET /api/v1/buku?penulis_id=... : semua buku (opsional filter penulis)."""
    penulis_id = get_int_param(request, 'penulis_id')
    buku = BukuService.get_all(request.dbsession, penulis_id=penulis_id)
    return BukuSchema(many=True).dump(buku)


@view_config(route_name='api_v1.buku_list', request_method='POST', renderer='json')
def create_buku(request):
    """POST /api/v1/buku : tambah buku untuk penulis tertentu."""
    data = load_json(request, BukuCreateSchema())
    buku = BukuService.create(request.dbsession, data)
    request.response.status = 201
    return BukuSchema().dump(buku)


@view_config(route_name='api_v1.buku', request_method='GET', renderer='json')
def get_buku(request):
    """GET /api/v1/buku/{id} : detail buku + data penulisnya."""
    buku = BukuService.get_by_id(request.dbsession, int(request.matchdict['id']))
    return BukuSchema().dump(buku)


@view_config(route_name='api_v1.buku', request_method='PUT', renderer='json')
def update_buku(request):
    """PUT /api/v1/buku/{id} : ubah data buku (parsial)."""
    buku = BukuService.get_by_id(request.dbsession, int(request.matchdict['id']))
    data = load_json(request, BukuUpdateSchema())
    buku = BukuService.update(request.dbsession, buku, data)
    return BukuSchema().dump(buku)


@view_config(route_name='api_v1.buku', request_method='DELETE')
def delete_buku(request):
    """DELETE /api/v1/buku/{id} : hapus buku."""
    buku = BukuService.get_by_id(request.dbsession, int(request.matchdict['id']))
    BukuService.delete(request.dbsession, buku)
    return HTTPNoContent()
