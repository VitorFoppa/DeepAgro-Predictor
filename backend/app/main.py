import os
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.database import engine, Base
from app.models.sensor import SensorData
from app.api.routes import router

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://user:pass@localhost/dbname")

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="EcoPredictor API",
    version="1.0.0",
    description="Sistema inteligente de monitoramento agrícola"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "project": "EcoPredictor",
        "status": "running",
        "database": "connected"
    }