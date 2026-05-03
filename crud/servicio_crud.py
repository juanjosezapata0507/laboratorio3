from sqlalchemy.orm import Session
from models.servicio import Servicio
from schemas.servicio_schema import ServicioCreate

def crear_servicio(db: Session, serv: ServicioCreate):
    nuevo = Servicio(**serv.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def obtener_servicios(db: Session):
    return db.query(Servicio).all()

def obtener_servicio_por_id(db: Session, id: int):
    return db.query(Servicio).filter(Servicio.id_servicio == id).first()  