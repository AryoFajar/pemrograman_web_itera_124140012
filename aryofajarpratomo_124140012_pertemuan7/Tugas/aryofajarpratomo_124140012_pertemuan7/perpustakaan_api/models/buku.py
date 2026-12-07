from sqlalchemy import Column, ForeignKey, Integer, String, Text
from sqlalchemy.orm import relationship

from .base import BaseModel


class Buku(BaseModel):
    """Buku milik satu penulis (many-to-one melalui foreign key penulis_id)."""
    __tablename__ = 'buku'

    judul = Column(String(200), nullable=False, index=True)
    isbn = Column(String(20), unique=True, nullable=False)
    tahun_terbit = Column(Integer, nullable=False)
    stok = Column(Integer, nullable=False, default=0)
    sinopsis = Column(Text, nullable=True)
    penulis_id = Column(
        Integer,
        ForeignKey('penulis.id', ondelete='RESTRICT'),
        nullable=False,
        index=True,
    )

    penulis = relationship('Penulis', back_populates='buku')

    def __repr__(self):
        return f"<Buku(judul='{self.judul}', isbn='{self.isbn}')>"
