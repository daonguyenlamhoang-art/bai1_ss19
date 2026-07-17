from fastapi import FastAPI
from database import Base, engine
from service import router

Base.metadata.create_all(bind=engine)
app = FastAPI(title="Supply Chain Management API")
app.include_router(router)