from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schemas.usuario_schema import UsuarioCreate, UsuarioResponse
from crud import usuario_crud

router = APIRouter()

@router.post("/usuarios", response_model=UsuarioResponse)
def crear_usuario(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    return usuario_crud.crear_usuario(db, usuario)

@router.get("/usuarios", response_model=list[UsuarioResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    return usuario_crud.obtener_usuarios(db)

@router.get("/usuarios/{id}", response_model=UsuarioResponse)
def obtener_usuario(id: int, db: Session = Depends(get_db)):
    return usuario_crud.obtener_usuario_por_id(db, id) 