from schemas.product import Product
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from db.config import get_session
import json
from pathlib import Path

async def seed(session: AsyncSession = Depends(get_session)):
    with open(Path(__file__).resolve().parent/"sample_data.json") as f:
        data = json.load(f)
    products = list(map(Product, data))
    print("products: ", products)
    # session.add_all(products)
    # await session.commit()