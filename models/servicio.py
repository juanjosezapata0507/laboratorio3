from sqlalchemy import Column, Integer, String
from models.base import Base

class Servicio(Base):
    __tablename__ = "servicios"
    __table_args__ = {"schema": "jwt_grupo_9"}
    id_servicio = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    descripcion = Column(String) 