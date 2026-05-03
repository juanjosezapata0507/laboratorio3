from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schemas.laboratorio_schema import LaboratorioCreate, LaboratorioResponse
from crud import laboratorio_crud

router = APIRouter()

@router.post("/laboratorios", response_model=LaboratorioResponse)
def crear_laboratorio(lab: LaboratorioCreate, db: Session = Depends(get_db)):
    return laboratorio_crud.crear_laboratorio(db, lab)

@router.get("/laboratorios", response_model=list[LaboratorioResponse])
def listar_laboratorios(db: Session = Depends(get_db)):
    return laboratorio_crud.obtener_laboratorios(db)

@router.get("/laboratorios/{id}", response_model=LaboratorioResponse)
def obtener_laboratorio(id: int, db: Session = Depends(get_db)):
    return laboratorio_crud.obtener_laboratorio_por_id(db, id)  