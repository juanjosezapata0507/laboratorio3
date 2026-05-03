from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from db import get_db
from schemas.ticket_schema import TicketCreate, TicketResponse
from crud import ticket_crud

router = APIRouter()

@router.post("/tickets", response_model=TicketResponse)
def crear_ticket(ticket: TicketCreate, db: Session = Depends(get_db)):
    return ticket_crud.crear_ticket(db, ticket)

@router.get("/tickets", response_model=list[TicketResponse])
def listar_tickets(db: Session = Depends(get_db)):
    return ticket_crud.obtener_tickets(db)

@router.get("/tickets/{id}", response_model=TicketResponse)
def obtener_ticket(id: int, db: Session = Depends(get_db)):
    return ticket_crud.obtener_ticket_por_id(db, id) 