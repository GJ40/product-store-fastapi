from sqlmodel import SQLModel
from sqlmodel.ext.asyncio.session import AsyncSession
from sqlalchemy.ext.asyncio import create_async_engine
from decouple import config

# taking env variables
ENVIRONMENT: str = config("ENVIRONMENT")
PORT: int = config("PORT", cast=int)

DB_USER: str = config("DB_USER")
DB_PASS: str = config("DB_PASS")
DB_NAME: str = config("DB_NAME")
DB_PORT: str = config("DB_PORT")
DB_HOST: str = config("DB_HOST")

if not DB_HOST:
    DB_HOST = "localhost"



# postgres database url
DATABASE_URL: str = f"postgresql+asyncpg://{DB_USER}:{DB_PASS}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

    
#  creating async engine
engine = create_async_engine(DATABASE_URL, echo=(ENVIRONMENT == "development"), future=True)

# creating session dependency
async def get_session():
    async with AsyncSession(engine) as session:
        yield session

# automatically create db and tables
async def create_db_and_tables():
    async with engine.begin() as conn:
        from schemas.product import Product
        await conn.run_sync(SQLModel.metadata.create_all)
