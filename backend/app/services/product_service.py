from sqlmodel.ext.asyncio.session import AsyncSession
from schemas.product import Product
from models.product_models import ProductBase
from sqlmodel import select

# get product by id
async def get_product(id: int, session: AsyncSession):
    product = await session.get(Product, id)
    return product

# get all products
async def get_all_products(session: AsyncSession):
    result = await session.exec(select(Product))
    products = result.all()
    return products

# create new product
async def create_product(newProduct: ProductBase, session: AsyncSession):
    newProduct = Product(**newProduct.model_dump())
    session.add(newProduct)
    await session.commit()
    await session.refresh(newProduct)
    return newProduct

# update product
async def update_product(product: Product, product_data: ProductBase, session: AsyncSession):
    for key, value in product_data.model_dump().items():
        if value:
            setattr(product, key, value)
    await session.commit()
    await session.refresh(product)
    return product

# delete product
async def delete_product(id: int, session: AsyncSession):
    await session.delete(Product, id)
    await session.commit()
