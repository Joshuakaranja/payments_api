# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth import router as auth_router
from payments import router as payment_router  # (you’ll create this next)

app = FastAPI(
    title="Payments API",
    version="1.0.0",
    description="A simple API for handling payments and integrations like M-PESA and PayPal.",
    docs_url="/docs",
    redoc_url="/redoc"
)

# Include routers
app.include_router(auth_router, prefix="/auth")
app.include_router(payment_router, prefix="/payments")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restrict this in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

@app.get("/health")
async def health_check():
    return {"status": "ok", "message": "Server running smoothly"}

@app.get("/")
async def root():
    return {"message": "Welcome to the Payments API"}
