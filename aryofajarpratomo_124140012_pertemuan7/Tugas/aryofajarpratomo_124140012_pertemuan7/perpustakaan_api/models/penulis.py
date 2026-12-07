from sqlalchemy import Column, String, Text
from sqlalchemy.orm import relationship

from .base import BaseModel


class Penulis(BaseModel):
    """Penulis buku. Satu penulis memiliki banyak buku (one-to-many)."""
    __tablename__ = 'penulis'

    nama = Column(String(100), nullable=False, index=True)
    email = Column(String(120), unique=True, nullable=False)
    negara = Column(String(50), nullable=True)
    biografi = Column(Text, nullable=True)

    buku = relationship('Buku', back_populates='penulis', order_by='Buku.id')

    @property
    def jumlah_buku(self):
        return len(self.buku)

    def __repr__(self):
        return f"<Penulis(nama='{self.nama}', email='{self.email}')>"
