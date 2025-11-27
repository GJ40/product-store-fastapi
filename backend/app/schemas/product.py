from sqlmodel import SQLModel, Field, Column
from typing import Optional
from datetime import datetime

# SQLModel schema for product
class Product(SQLModel, table=True):
    __tablename__ = "products"
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str = Field(max_length=255, nullable=False)
    price: float = Field(nullable=False)
    image_url: str = Field(max_length=255, nullable=False)
    created_at: datetime = Field(datetime.now())
