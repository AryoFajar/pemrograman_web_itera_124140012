from typing import List, Optional

from ..models.penulis import Penulis
from .exceptions import ConflictError, NotFoundError


class PenulisService:
    """Logika bisnis untuk entitas Penulis."""

    @staticmethod
    def get_all(dbsession, nama: Optional[str] = None) -> List[Penulis]:
        query = dbsession.query(Penulis)
        if nama:
            query = query.filter(Penulis.nama.ilike(f'%{nama}%'))
        return query.order_by(Penulis.id).all()

    @staticmethod
    def get_by_id(dbsession, penulis_id: int) -> Penulis:
        penulis = dbsession.get(Penulis, penulis_id)
        if penulis is None:
            raise NotFoundError('id', f'Penulis dengan id {penulis_id} tidak ditemukan.')
        return penulis

    @staticmethod
    def get_by_email(dbsession, email: str) -> Optional[Penulis]:
        return dbsession.query(Penulis).filter(Penulis.email == email).first()

    @classmethod
    def _pastikan_email_unik(cls, dbsession, email: str, kecuali_id: int = None):
        existing = cls.get_by_email(dbsession, email)
        if existing is not None and existing.id != kecuali_id:
            raise ConflictError('email', 'Email penulis sudah terdaftar.')

    @classmethod
    def create(cls, dbsession, data: dict) -> Penulis:
        cls._pastikan_email_unik(dbsession, data['email'])
        penulis = Penulis(**data)
        dbsession.add(penulis)
        dbsession.flush()
        return penulis

    @classmethod
    def update(cls, dbsession, penulis: Penulis, data: dict) -> Penulis:
        if 'email' in data:
            cls._pastikan_email_unik(dbsession, data['email'], kecuali_id=penulis.id)
        for field, value in data.items():
            setattr(penulis, field, value)
        dbsession.flush()
        return penulis

    @staticmethod
    def delete(dbsession, penulis: Penulis) -> None:
        """Penulis hanya boleh dihapus jika tidak memiliki buku."""
        if penulis.buku:
            raise ConflictError(
                'penulis',
                f'Penulis masih memiliki {len(penulis.buku)} buku. '
                'Hapus atau pindahkan bukunya terlebih dahulu.',
            )
        dbsession.delete(penulis)
        dbsession.flush()
