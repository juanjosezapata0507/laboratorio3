from pydantic import BaseModel

class LaboratorioBase(BaseModel):
    nombre: str
    ubicacion: str

class LaboratorioCreate(LaboratorioBase):
    pass

class LaboratorioResponse(LaboratorioBase):
    id_laboratorio: int

    class Config:
        from_attributes = True 