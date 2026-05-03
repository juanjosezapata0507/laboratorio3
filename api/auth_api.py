#from fastapi import APIRouter, Depends, HTTPException
#from sqlalchemy.orm import Session
#from db import get_db
#from models.usuario import Usuario
#from auth import verify_password, create_token

#router = APIRouter()

#@router.post("/login")
#def login(correo: str, password: str, db: Session = Depends(get_db)):
 #   user = db.query(Usuario).filter(Usuario.correo == correo).first()
#
 #   if not user or not verify_password(password, user.password):
  #      raise HTTPException(status_code=401, detail="Credenciales incorrectas")
#
 #   token = create_token({"sub": user.correo})
#
 #   return {"access_token": token, "token_type": "bearer"}

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordRequestForm
from db import get_db
from models.usuario import Usuario
from auth import verify_password, create_token

router = APIRouter()

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = db.query(Usuario).filter(Usuario.correo == form_data.username).first()

    if not user:
        raise HTTPException(status_code=401, detail="Usuario no encontrado")

    if not verify_password(form_data.password, user.password):
        raise HTTPException(status_code=401, detail="Password incorrecto")

    token = create_token({"sub": user.correo})

    return {"access_token": token, "token_type": "bearer"} 