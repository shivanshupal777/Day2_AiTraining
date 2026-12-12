from fastapi import HTTPException, status

from sqlalchemy.exc import SQLAlchemyError

from sqlalchemy.orm import Session

from models.ticket_model import SupportTicket

from schemas.ticket_schema import TicketCreate, TicketStatusUpdate
 
 
def create_ticket(db: Session, data: TicketCreate):

    try:

        ticket = SupportTicket(**data.model_dump())

        db.add(ticket)

        db.commit()

        db.refresh(ticket)

        return ticket

    except SQLAlchemyError as e:

        db.rollback()

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to create support ticket",

        )
 
 
def get_all_tickets(db: Session):

    return db.query(SupportTicket).all()
 
 
def get_ticket_by_id(db: Session, ticket_id: int):

    ticket = db.query(SupportTicket).filter(SupportTicket.ticket_id == ticket_id).first()

    if not ticket:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail=f"Ticket with id {ticket_id} not found",

        )

    return ticket
 
 
def get_high_priority_tickets(db: Session):

    return db.query(SupportTicket).filter(SupportTicket.priority == "High").all()
 
 
def update_ticket_status(db: Session, ticket_id: int, data: TicketStatusUpdate):

    ticket = get_ticket_by_id(db, ticket_id)

    try:

        ticket.status = data.status

        db.commit()

        db.refresh(ticket)

        return ticket

    except SQLAlchemyError as e:

        db.rollback()

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to update ticket status",

        )
 
 
def delete_ticket(db: Session, ticket_id: int):

    ticket = get_ticket_by_id(db, ticket_id)

    try:

        db.delete(ticket)

        db.commit()

        return {"message": f"Ticket {ticket_id} deleted successfully"}

    except SQLAlchemyError as e:

        db.rollback()

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to delete ticket",

        )
 