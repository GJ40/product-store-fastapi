from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import APIRouter, Depends, status
from models.product_models import ProductBase
from schemas.product import Product
from services.product_service import get_all_products, create_product, get_product, update_product
from db.config import get_session

router = APIRouter(prefix="/api/products", tags=["Product"])

@router.get("/", status_code=status.HTTP_200_OK)
async def products_get(session: AsyncSession = Depends(get_session)):
    try:
        products = await get_all_products(session)
        return {"success": True, "status_code": status.HTTP_200_OK, "data": products}
    except Exception as e:
        print("Error while fetching products: ", e)
        return {"success": False, "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR, "message": "Server Error"}


@router.get("/{id}", status_code=status.HTTP_200_OK)
async def product_get(id: int,session: AsyncSession = Depends(get_session)):
    try:
        product = await get_product(id, session)
        if not product:
            return {"success": False, "status_code": status.HTTP_404_NOT_FOUND, "message": "Product not found."}
        return {"success": True, "status_code": status.HTTP_200_OK, "data": product}
    except Exception as e:
        print("Error while fetching products: ", e)
        return {"success": False, "status_code": status.HTTP_500_INTERNAL_SERVER_ERROR, "message": "Server Error"}


@router.post("/")
async def product_create(product: ProductBase, session: AsyncSession = Depends(get_session)):
    try:
        if not product.name or not product.price or not product.image_url:
            return {"success": False, "status_code": status.HTTP_400_BAD_REQUEST, "message": "Please fill all fields."}
        # session = await get_session()
        product = await create_product(product, session)
        return {"success": True, "data": product, "status_code": status.HTTP_201_CREATED, "message": "new product created"}
    except Exception as e:
        print("Error while creating product: ", e)
        return {"success": False, "status_code": status.HTTP_400_BAD_REQUEST, "message": "Failed to create product."}

@router.put("/{id}")
async def product_update(id: int, product_data: ProductBase, session: AsyncSession = Depends(get_session)):
    try:
        # session = await get_session()
        product = await get_product(id, session)
        if not product:
            return {"success": False, "status_code": status.HTTP_404_NOT_FOUND, "message": "Product not found."}
        product = await update_product(product, product_data, session)
        return {"success": True, "status_code": status.HTTP_200_OK, "data": product, "message": "Product updated successfully."}
    except Exception as e:
        print("Error while updating product: ", e)
        return {"success": False, "status_code": status.HTTP_400_BAD_REQUEST, "message": "Failed to create product."}

@router.delete("/{id}")
async def product_delete(id: int, session: AsyncSession = Depends(get_session)):
    try:
        # session = await get_session()
        product = await get_product(id, session)
        if not product:
            return {"success": False, "status_code": status.HTTP_404_NOT_FOUND, "message": "Product not found."}
        await session.delete(product)
        await session.commit()
        return {"success": True, "data": {"id": product.id}, "status_code": status.HTTP_200_OK, "message": "Product deleted successfully."}
    except Exception as e:
        print("Error while deleting product: ", e)
        return {"success": False, "status_code": status.HTTP_400_BAD_REQUEST, "message": "Failed to delete product."}