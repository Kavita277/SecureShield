from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.routes.auth import router as auth_router
from app.routes.simulator import router as simulator_router

app = FastAPI(
    title="SecureShield API",
    description="Authentication Security Simulator Backend",
    version="1.0.0",
)

# Allow React frontend to communicate with FastAPI
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router)
app.include_router(simulator_router)


@app.get("/")
def home():
    return {"message": "Welcome to SecureShield API 🚀"}


@app.get("/health")
def health():
    return {"status": "healthy"}
