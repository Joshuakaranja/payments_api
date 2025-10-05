from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from auth import router as auth_router

#create an instance for fast api

app = FastAPI(
    title = " Payments API",
    version = "1.0.0",
    description = " a simple api for handling payments and intergrations like MPESA and PAYPAL"
)

app.include_router(auth_router, prefix="/auth")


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
    return {"status":"ok", "messsage":"server running smoothly"}

#example root endpoint

@app.get("/")
async def root ():
    return {"message":" welcome to Payments API"}

