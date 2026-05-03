from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schemas.servicio_schema import ServicioCreate, ServicioResponse
from crud import servicio_crud

router = APIRouter()

@router.post("/servicios", response_model=ServicioResponse)
def crear_servicio(serv: ServicioCreate, db: Session = Depends(get_db)):
    return servicio_crud.crear_servicio(db, serv)

@router.get("/servicios", response_model=list[ServicioResponse])
def listar_servicios(db: Session = Depends(get_db)):
    return servicio_crud.obtener_servicios(db)

@router.get("/servicios/{id}", response_model=ServicioResponse)
def obtener_servicio(id: int, db: Session = Depends(get_db)):
    return servicio_crud.obtener_servicio_por_id(db, id)  