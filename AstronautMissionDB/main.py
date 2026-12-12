from fastapi import FastAPI, Depends, status

from sqlalchemy.orm import Session

from config.database import Base, engine, get_db

from models import mission_model

from schemas.mission_schema import MissionCreate, MissionUpdate, MissionResponse

from services import mission_service
 
Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="Astronaut Space Mission Management System")
 
@app.post("/missions", response_model=MissionResponse, status_code=status.HTTP_201_CREATED)

def add_mission(mission: MissionCreate, db: Session = Depends(get_db)):

    return mission_service.create_mission(db, mission)
 
@app.get("/missions", response_model=list[MissionResponse])

def get_all_missions(db: Session = Depends(get_db)):

    return mission_service.get_all_missions(db)
 
@app.get("/missions/active", response_model=list[MissionResponse])

def get_active_missions(db: Session = Depends(get_db)):

    return mission_service.get_active_missions(db)
 
@app.get("/missions/{id}", response_model=MissionResponse)

def get_mission_by_id(id: int, db: Session = Depends(get_db)):

    return mission_service.get_mission_by_id(db, id)
 
@app.put("/missions/{id}", response_model=MissionResponse)

def update_mission(id: int, mission: MissionUpdate, db: Session = Depends(get_db)):

    return mission_service.update_mission(db, id, mission)
 
@app.delete("/missions/{id}")

def delete_mission(id: int, db: Session = Depends(get_db)):

    return mission_service.delete_mission(db, id)
 