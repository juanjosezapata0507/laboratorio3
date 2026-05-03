from sqlalchemy.orm import Session
from models.laboratorio import Laboratorio
from schemas.laboratorio_schema import LaboratorioCreate

def crear_laboratorio(db: Session, lab: LaboratorioCreate):
    nuevo = Laboratorio(**lab.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def obtener_laboratorios(db: Session):
    return db.query(Laboratorio).all()

def obtener_laboratorio_por_id(db: Session, id: int):
    return db.query(Laboratorio).filter(Laboratorio.id_laboratorio == id).first()  