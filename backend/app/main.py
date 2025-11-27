from fastapi import FastAPI
import uvicorn
from db.config import ENVIRONMENT, PORT, create_db_and_tables
from contextlib import asynccontextmanager
from routers.product_router import router as product_router
from fastapi.middleware.cors import CORSMiddleware
from decouple import config
from seeds.seeding import seed

ORIGIN = config("ORIGIN")

# create db and tables
@asynccontextmanager
async def lifespan(app: FastAPI):
    # create db and tables
    await create_db_and_tables()
    # if ENVIRONMENT == "development":
    #     await seed()
    yield

app = FastAPI(title="Product Store API", lifespan=lifespan)

# add middlewares
app.add_middleware(
    CORSMiddleware,
    allow_origins=[ORIGIN if ORIGIN else "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# simple GET endpoint
@app.get("/")
async def root():
    return {"message": "Hello World"}

# include product router
app.include_router(product_router)


if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=PORT, reload=(ENVIRONMENT == "development"))