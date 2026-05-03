from pydantic import BaseModel

class UsuarioBase(BaseModel):
    nombre: str
    correo: str
    password: str
    rol: str

class UsuarioCreate(UsuarioBase):
    pass

class UsuarioResponse(UsuarioBase):
    id_usuario: int

    class Config:
        from_attributes = True 