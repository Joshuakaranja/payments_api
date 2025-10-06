from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.auth import router as auth_router
from app.routes.payments import router as payments_router


#create an instance for fast api

app = FastAPI(
    title = " Payments API",
    version = "1.0.0",
    description = " a simple api for handling payments and intergrations like MPESA and PAYPAL"
)

app.include_router(auth_router, prefix="/auth")
app.include_router(payments_router, prefix="/payments",tags=["payments"])




#CORS setup - allows cross-origin requests from the frontend application

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"], #. in production specify domains
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
    )
#health check endpoint

@app.get("/health")
async def health_check():
    return {"status":"ok", "message":"server running smoothly"}

#example root endpoint

@app.get("/")
async def root ():
    return {"message":" welcome to Payments API"}

