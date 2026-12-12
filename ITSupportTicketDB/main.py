from typing import List

from fastapi import Depends, FastAPI, status

from sqlalchemy.orm import Session

from config.database import Base, engine, get_db


from models import ticket_model

from schemas.ticket_schema import TicketCreate, TicketResponse, TicketStatusUpdate

from services import ticket_service
 

Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="IT Support Ticket Management System")
 
 
@app.post("/tickets", response_model=TicketResponse, status_code=status.HTTP_201_CREATED)

def create_ticket(data: TicketCreate, db: Session = Depends(get_db)):

    return ticket_service.create_ticket(db, data)
 
 
@app.get("/tickets", response_model=List[TicketResponse])

def get_all_tickets(db: Session = Depends(get_db)):

    return ticket_service.get_all_tickets(db)
 
 
@app.get("/tickets/high-priority", response_model=List[TicketResponse])

def get_high_priority_tickets(db: Session = Depends(get_db)):

    return ticket_service.get_high_priority_tickets(db)
 
 
@app.get("/tickets/{id}", response_model=TicketResponse)

def get_ticket_by_id(id: int, db: Session = Depends(get_db)):

    return ticket_service.get_ticket_by_id(db, id)
 
 
@app.put("/tickets/{id}", response_model=TicketResponse)

def update_ticket_status(id: int, data: TicketStatusUpdate, db: Session = Depends(get_db)):

    return ticket_service.update_ticket_status(db, id, data)
 
 
@app.delete("/tickets/{id}")

def delete_ticket(id: int, db: Session = Depends(get_db)):

    return ticket_service.delete_ticket(db, id)
 