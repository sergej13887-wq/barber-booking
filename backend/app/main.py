
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Загружаем все модели SQLAlchemy
from app import models
from app.api.auth import router as auth_router


app = FastAPI(
    title="Barber Booking API",
    description="API сервиса онлайн-записи в барбершоп",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "Welcome to Barber Booking API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }
