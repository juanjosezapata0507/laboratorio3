from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from models.base import Base

class Ticket(Base):
    __tablename__ = "tickets"
    __table_args__ = {"schema": "jwt_grupo_9"}

    id_ticket = Column(Integer, primary_key=True, index=True)

    id_usuario = Column(Integer, ForeignKey("jwt_grupo_9.usuarios.id_usuario"))
    id_laboratorio = Column(Integer, ForeignKey("jwt_grupo_9.laboratorios.id_laboratorio"))
    id_servicio = Column(Integer, ForeignKey("jwt_grupo_9.servicios.id_servicio"))

    estado = Column(String)  

    # Relaciones (opcional)
    usuario = relationship("Usuario")
    laboratorio = relationship("Laboratorio")
    servicio = relationship("Servicio") 