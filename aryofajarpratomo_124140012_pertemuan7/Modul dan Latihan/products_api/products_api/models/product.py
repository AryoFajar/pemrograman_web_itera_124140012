from sqlalchemy import Column, String, Float, Text, Boolean
from .base import BaseModel


class Product(BaseModel):
    """Model for products."""
    __tablename__ = 'products'

    name = Column(String(100), nullable=False, index=True)
    description = Column(Text, nullable=True)
    price = Column(Float, nullable=False)
    sku = Column(String(50), unique=True, nullable=False)
    is_active = Column(Boolean, default=True)

    def __repr__(self):
        return f"<Product(name='{self.name}', sku='{self.sku}')>"
