from sqlalchemy.orm import Session
from models.usuario import Usuario
from schemas.usuario_schema import UsuarioCreate
from auth import hash_password

def crear_usuario(db: Session, usuario: UsuarioCreate):
    #nuevo = Usuario(**usuario.dict())
    from auth import hash_password

    data = usuario.dict()
    if not data["password"].startswith("$2b$"): 
        data["password"] = hash_password(data["password"])


    
    nuevo = Usuario(**data) 
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)  
    return nuevo

def obtener_usuarios(db: Session):
    return db.query(Usuario).all()

def obtener_usuario_por_id(db: Session, id: int):
    return db.query(Usuario).filter(Usuario.id_usuario == id).first() 