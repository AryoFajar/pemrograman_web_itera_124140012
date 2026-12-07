from typing import List, Optional

from ..models.buku import Buku
from .exceptions import ConflictError, NotFoundError
from .penulis import PenulisService


class BukuService:
    """Logika bisnis untuk entitas Buku."""

    @staticmethod
    def get_all(dbsession, penulis_id: Optional[int] = None) -> List[Buku]:
        query = dbsession.query(Buku)
        if penulis_id is not None:
            query = query.filter(Buku.penulis_id == penulis_id)
        return query.order_by(Buku.id).all()

    @staticmethod
    def get_by_id(dbsession, buku_id: int) -> Buku:
        buku = dbsession.get(Buku, buku_id)
        if buku is None:
            raise NotFoundError('id', f'Buku dengan id {buku_id} tidak ditemukan.')
        return buku

    @staticmethod
    def get_by_isbn(dbsession, isbn: str) -> Optional[Buku]:
        return dbsession.query(Buku).filter(Buku.isbn == isbn).first()

    @staticmethod
    def _pastikan_penulis_ada(dbsession, penulis_id: int):
        try:
            return PenulisService.get_by_id(dbsession, penulis_id)
        except NotFoundError:
            raise NotFoundError(
                'penulis_id', f'Penulis dengan id {penulis_id} tidak ditemukan.'
            )

    @classmethod
    def create(cls, dbsession, data: dict) -> Buku:
        cls._pastikan_penulis_ada(dbsession, data['penulis_id'])
        if cls.get_by_isbn(dbsession, data['isbn']):
            raise ConflictError('isbn', 'Buku dengan ISBN ini sudah ada.')
        buku = Buku(**data)
        dbsession.add(buku)
        dbsession.flush()
        dbsession.refresh(buku)
        return buku

    @classmethod
    def update(cls, dbsession, buku: Buku, data: dict) -> Buku:
        if 'penulis_id' in data:
            cls._pastikan_penulis_ada(dbsession, data['penulis_id'])
        for field, value in data.items():
            setattr(buku, field, value)
        dbsession.flush()
        dbsession.refresh(buku)
        return buku

    @staticmethod
    def delete(dbsession, buku: Buku) -> None:
        dbsession.delete(buku)
        dbsession.flush()
