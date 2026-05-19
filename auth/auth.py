from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from datetime import datetime, timezone, timedelta
from config import settings

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login") 

def create_access_token(subject: str, rol: str):
    expire = datetime.now(timezone.utc) + timedelta(minutes=30)
    token = jwt.encode(
        {'sub': subject, 'rol': rol, 'exp': expire},
        settings.SECRET_KEY_JWT,
        algorithm=settings.ALGORITHM
    )
    return token


async def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=401,
        detail="Token inválido o expirado",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        
        payload = jwt.decode(
            token, 
            settings.SECRET_KEY_JWT, 
            algorithms=[settings.ALGORITHM]
        )
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
            
        return email
        
    except JWTError:
        raise credentials_exception