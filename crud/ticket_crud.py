from sqlalchemy.orm import Session
from models.ticket import Ticket
from schemas.ticket_schema import TicketCreate

def crear_ticket(db: Session, ticket: TicketCreate):
    nuevo = Ticket(**ticket.dict())
    db.add(nuevo)
    db.commit()
    db.refresh(nuevo)
    return nuevo

def obtener_tickets(db: Session):
    return db.query(Ticket).all()

def obtener_ticket_por_id(db: Session, id: int):
    return db.query(Ticket).filter(Ticket.id_ticket == id).first()  