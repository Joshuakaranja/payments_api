from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer , OAuth2PasswordRequestForm
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext


router = APIRouter()

# configurations for JWT

SECRET_KEY = "super_secret_key" #can be changed in production
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

#mock user database

fake_users_db = {}

# helpers for password hashing and verification

def hash_password(password: str):
    return pwd_context.hash(password)

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(data: dict, expires_delta:  timedelta | None= None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

#register user

@router.post("/register")
async def register_user(username : str , password: str):
    if username in fake_users_db:
        raise HTTPException(status_code =400, detail="User already exists")
    hash_pw=hash_password(password)
    fake_users_db[username]= {"username ": username,"hashed_pw": hashed_pw}
    return {"message":"User registered successfully!"}

# login user

@router.post("/login")
async def login (form_data : OAuth2PasswordRequestForm = Depends()):
    user = fake_users_db.get(form_data.username)
    if not user or not verify_password(form_data.password, user["hashed_pw"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    access_token= create_access_token(data={"sub": form_data.username})
    return{"access token": access_token, "token_type":"bearer"}

#verify token

def get_current_user(token:str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if username is None:
            raise HTTPException(status_code = 401, detail= "Invalid token")
        return username
    except JWTError:
        raise HTTPException(statsu_code = 401, detail = "Invalid or expired token")


#protected route

@router.get("/profile")
async def read_profile(current_user: str = Depends(get_current_user)):
    return{"message": f"Welcome back,{current_user}!"}