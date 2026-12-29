from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.search import router as search_router
from database import init_db

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("DB activating...")
    init_db()
    print("DB activating complete!")
    yield

    print("DB shutting down...")


app = FastAPI(lifespan=lifespan)
app.include_router(search_router)
