from pydantic import BaseModel

# pydantic models for data validation

# Product BaseModel
class ProductBase(BaseModel):
    name: str
    price: float
    image_url: str