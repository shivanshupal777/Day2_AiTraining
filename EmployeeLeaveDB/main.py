from typing import List
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from config.database import engine, Base, get_db
from schemas.leave_schema import LeaveCreate, LeaveUpdate, LeaveResponse
from services import leave_service
 
app = FastAPI(
    title="Employee Leave Policy Management System",
    version="1.0.0"
)
 
Base.metadata.create_all(bind=engine)
 
@app.get("/")
def home():
    return {"message": "Employee Leave Management API is running"}
 
@app.post("/leaves", response_model=LeaveResponse, status_code=201)
def apply_leave(leave: LeaveCreate, db: Session = Depends(get_db)):
    return leave_service.create_leave(db, leave)
 
@app.get("/leaves", response_model=List[LeaveResponse])
def get_all_leaves(db: Session = Depends(get_db)):
    return leave_service.get_all_leaves(db)
 
@app.get("/leaves/pending", response_model=List[LeaveResponse])
def get_pending_leaves(db: Session = Depends(get_db)):
    return leave_service.get_pending_leaves(db)
 
@app.get("/leaves/{id}", response_model=LeaveResponse)
def get_leave(id: int, db: Session = Depends(get_db)):
    return leave_service.get_leave_by_id(db, id)
 
@app.put("/leaves/{id}", response_model=LeaveResponse)
def update_leave_status(id: int, leave_data: LeaveUpdate, db: Session = Depends(get_db)):
    return leave_service.update_leave_status(db, id, leave_data)
 
@app.delete("/leaves/{id}")
def delete_leave(id: int, db: Session = Depends(get_db)):
    return leave_service.delete_leave(db, id)
 