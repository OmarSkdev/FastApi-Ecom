
from fastapi import APIRouter, status, Depends, HTTPException
from sqlmodel.ext.asyncio.session import AsyncSession

from nucleo.db import get_sesion
from crud import crud_usuario
from schemas import CrearUsuario, ListarUsuario
from typing import Annotated


from nucleo.seguridad import verificar_password
from nucleo.auth import crear_acceso_token, obtener_usuario_actual

from model.models import Usuario

from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import selectinload



router = APIRouter()

@router.post("/", status_code=status.HTTP_201_CREATED, response_model=ListarUsuario)
async def crear_nuevo_usuario(
    data_usuario: CrearUsuario,
    sesion: AsyncSession = Depends(get_sesion)
):

    usario_existente = await crud_usuario.obtener_usuario_por_nombreusuario(
        nombreusuario=data_usuario.nombreusuario, sesion=sesion
    )

    if usario_existente:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="El nombre de usuario ya está en uso."
        )
    nuevo_usuario = await crud_usuario.crear_usuario(
        usuario_data=data_usuario, sesion=sesion
    )
    return nuevo_usuario

@router.get("/{usuario_id}", response_model=ListarUsuario)
async def obtener_usuario_detalles(
    usuario_id: int,
    sesion: AsyncSession = Depends(get_sesion)
):
    usuario = await crud_usuario.obtener_usuario_por_id(usuario_id=usuario_id, sesion=sesion)
    if not usuario:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Usuario con ID {usuario_id} no encontrado."
        )
    return usuario

@router.get("/mi_sesion/", response_model=ListarUsuario)
async def leer_mi_usuario(
    usuario_actual: Annotated[Usuario, Depends(obtener_usuario_actual)]
):
    return usuario_actual

@router.post("/token", response_model=dict)
async def login_for_access_token(
        form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
        sesion: AsyncSession = Depends(get_sesion)):

    usuario = await crud_usuario.obtener_usuario_por_nombreusuario(
        nombreusuario=form_data.username, sesion=sesion
    )

    if not usuario or not verificar_password(form_data.password, usuario.password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Credenciales incorrectas",
            headers={"WWW-Authenticate": "Bearer"}
        )

    access_token = crear_acceso_token(data={"sub": usuario.nombreusuario})
    return {"access_token": access_token, "token_type": "bearer"}


