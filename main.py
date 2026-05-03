from fastapi import FastAPI
from db import engine
from models.base import Base

app = FastAPI()

#Base.metadata.create_all(bind=engine)

#Base.metadata.drop_all(bind=engine)  
Base.metadata.create_all(bind=engine)




from models import usuario  
from models import laboratorio 
from models import servicio  
from models import ticket
from api import usuario_api

app.include_router(usuario_api.router)  

from api import laboratorio_api

app.include_router(laboratorio_api.router)   

from api import servicio_api

app.include_router(servicio_api.router)  

from api import ticket_api

app.include_router(ticket_api.router)

from api import auth_api

app.include_router(auth_api.router) 



Base.metadata.create_all(bind=engine)



