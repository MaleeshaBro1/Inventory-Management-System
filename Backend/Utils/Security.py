from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from passlib.context import CryptContext
from datetime import datetime, timedelta
from jose import JWTError, jwt

SECRET_KEY = "User_Error_589745621554886632548897451236598v"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2 = OAuth2PasswordBearer(tokenUrl="auth/login")

pass_context = CryptContext(
    schemes = ["bcrypt"],
    deprecated = "auto"
)

def get_curr_user(token: str = Depends(oauth2)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

def create_acct(data: dict, expire_time: timedelta | None = None):
    to_encode = data.copy()

    expire = datetime.utcnow() + (
        expire_time or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )

    to_encode.update({"exp": expire})

    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)


def hash_pass(password: str) -> str:
    return pass_context.hash(password)

def verify_pass(plain_pass: str, hashed_pass: str) -> bool:
    return pass_context.verify(plain_pass, hashed_pass)