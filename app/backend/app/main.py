from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.router import api_router


app = FastAPI(
    title="MoneyMind AI API",
    description="Backend API for MoneyMind AI",
    version="1.0.0",
)

# Allow the deployed website and local development frontend.
ALLOWED_ORIGINS = [
    "https://moneymind-ai-frontend.onrender.com",
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://moneymind-ai-frontend.onrender.com",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
)

# Register API routes.
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "name": "MoneyMind AI API",
        "message": "MoneyMind AI backend is running.",
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "MoneyMind AI API",
    }