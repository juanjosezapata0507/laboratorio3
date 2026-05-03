from pydantic import BaseModel

class TicketBase(BaseModel):
    id_usuario: int
    id_laboratorio: int
    id_servicio: int
    estado: str

class TicketCreate(TicketBase):
    pass

class TicketResponse(TicketBase):
    id_ticket: int

    class Config:
        from_attributes = True  