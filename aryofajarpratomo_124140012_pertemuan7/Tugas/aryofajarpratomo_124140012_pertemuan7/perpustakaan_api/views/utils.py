from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest, HTTPNotFound
from pyramid.view import exception_view_config

from ..services.exceptions import ServiceError


def load_json(request, schema):
    """Baca body JSON lalu validasi dengan schema Marshmallow."""
    try:
        payload = request.json_body
    except ValueError:
        raise HTTPBadRequest(json={'errors': {'body': ['Payload JSON tidak valid.']}})
    if not isinstance(payload, dict):
        raise HTTPBadRequest(json={'errors': {'body': ['Payload harus berupa objek JSON.']}})
    try:
        return schema.load(payload)
    except ValidationError as err:
        raise HTTPBadRequest(json={'errors': err.messages})


def get_int_param(request, name):
    """Ambil query param integer opsional (mis. ?penulis_id=1)."""
    value = request.params.get(name)
    if value in (None, ''):
        return None
    try:
        return int(value)
    except ValueError:
        raise HTTPBadRequest(json={'errors': {name: ['Harus berupa bilangan bulat.']}})


@exception_view_config(ServiceError, renderer='json')
def service_error_view(exc, request):
    """Ubah error service layer menjadi respons JSON dengan status yang sesuai."""
    request.response.status = exc.status_code
    return exc.to_dict()


@exception_view_config(HTTPNotFound, renderer='json')
def not_found_view(exc, request):
    request.response.status = 404
    return {'errors': {'url': [f'Endpoint {request.path} tidak ditemukan.']}}
