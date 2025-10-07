from fastapi import FastAPI
from app.core.db import create_db_and_tables
from app.core.config import settings
from app.routers.animal import router as animal_router
from app.routers.auth import router as auth_router
from app.routers.user import router as user_router
from app.routers.product_type import router as product_type_router
from app.routers.product import router as product_router

app = FastAPI()

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

app.include_router(animal_router)
app.include_router(auth_router)
app.include_router(product_type_router)
app.include_router(product_router)
app.include_router(user_router, prefix=settings.API_V1_STR)

@app.get("/")
def read_root():
    return {"Hello": "World"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
