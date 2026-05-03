from sqlalchemy import Column, Integer, String
from models.base import Base

class Laboratorio(Base):
    __tablename__ = "laboratorios" 
    __table_args__ = {"schema": "jwt_grupo_9"}    

    id_laboratorio = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    ubicacion = Column(String) 