from sqlalchemy import Column, Integer, String
from models.base import Base

class Usuario(Base):
    __tablename__ = "usuarios"
    __table_args__ = {"schema": "jwt_grupo_9"}

    id_usuario = Column(Integer, primary_key=True, index=True)
    nombre = Column(String)
    correo = Column(String, unique=True, index=True)
    password = Column(String)
    rol = Column(String)
