from fastapi import HTTPException
from sqlalchemy.orm import Session
from models.leave_model import EmployeeLeave
from schemas.leave_schema import LeaveCreate, LeaveUpdate

 
def create_leave(db: Session, leave: LeaveCreate):
    new_leave = EmployeeLeave(
        employee_name=leave.employee_name,
        department=leave.department,
        leave_type=leave.leave_type,
        number_of_days=leave.number_of_days,
        approval_status=leave.approval_status
    )
    db.add(new_leave)
    db.commit()
    db.refresh(new_leave)
    return new_leave
 
def get_all_leaves(db: Session):
    return db.query(EmployeeLeave).all()
 
def get_pending_leaves(db: Session):
    return db.query(EmployeeLeave).filter(EmployeeLeave.approval_status == "Pending").all()
 
def get_leave_by_id(db: Session, leave_id: int):
    leave = db.query(EmployeeLeave).filter(EmployeeLeave.leave_id == leave_id).first()
    if not leave:
        raise HTTPException(status_code=404, detail="Leave request not found")
    return leave
 
def update_leave_status(db: Session, leave_id: int, leave_data: LeaveUpdate):
    leave = get_leave_by_id(db, leave_id)
    leave.approval_status = leave_data.approval_status
    db.commit()
    db.refresh(leave)
    return leave
 
def delete_leave(db: Session, leave_id: int):
    leave = get_leave_by_id(db, leave_id)
    db.delete(leave)
    db.commit()
    return {"message": f"Leave ID {leave_id} deleted successfully"}

 