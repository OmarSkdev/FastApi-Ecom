from datetime import timedelta
from datetime import datetime, timedelta, timezone
from typing import Optional, Annotated
from fastapi import Depends, HTTPException, status
from jose import jwt, JWTError
from sqlmodel import Session

from decouple import config
from fastapi.security import OAuth2PasswordBearer
from .db import get_sesion
from crud.crud_usuario import obtener_usuario_por_nombreusuario



SECRET_KEY = config("SECRET_KEY")
ALGORITHM = config("ALGORITHM")
ACCESS_TOKEN_EXPIRE_MINUTES = 30

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

def crear_acceso_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

async def obtener_usuario_actual(
        token: Annotated[str, Depends(oauth2_scheme)],
        sesion: Annotated[Session, Depends(get_sesion)]
):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="No se pudo validar las credenciales",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        nombreusuario: str = payload.get("sub")
        if nombreusuario is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
    usuario = await obtener_usuario_por_nombreusuario(nombreusuario=nombreusuario, sesion=sesion)
    
    if usuario is None:
        raise credentials_exception
    return usuario

def rol_chequeado(roles: list[str]):
    def chequear_rol(usuario_actual: Annotated[dict, Depends(obtener_usuario_actual)]):
        if usuario_actual.rol not in roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="No tienes permiso para realizar esta acción"
            )
        return usuario_actual
    return chequear_rol


def es_admin():
    return rol_chequeado(["admin"])

def es_cliente():
    return rol_chequeado(["cliente"])

