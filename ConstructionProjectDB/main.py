from typing import List

from fastapi import Depends, FastAPI, status

from sqlalchemy.orm import Session
 
from config.database import Base, engine, get_db

from schemas.project_schema import ProjectCreate, ProjectResponse, ProjectUpdate

from services import project_service
 
Base.metadata.create_all(bind=engine)
 
app = FastAPI(title="Construction Project Management System")
 
 
@app.post("/projects", response_model=ProjectResponse, status_code=status.HTTP_201_CREATED)

def add_project(project: ProjectCreate, db: Session = Depends(get_db)):

    return project_service.create_project(db, project)
 
 
@app.get("/projects", response_model=List[ProjectResponse])

def get_all_projects(db: Session = Depends(get_db)):

    return project_service.get_all_projects(db)
 
 
@app.get("/projects/below-50", response_model=List[ProjectResponse])

def get_incomplete_projects(db: Session = Depends(get_db)):

    return project_service.get_projects_below_50(db)
 
 
@app.get("/projects/{id}", response_model=ProjectResponse)

def get_project_by_id(id: int, db: Session = Depends(get_db)):

    return project_service.get_project_by_id(db, id)
 
 
@app.put("/projects/{id}", response_model=ProjectResponse)

def update_project(id: int, project: ProjectUpdate, db: Session = Depends(get_db)):

    return project_service.update_project(db, id, project)
 
 
@app.delete("/projects/{id}")

def delete_project(id: int, db: Session = Depends(get_db)):

    return project_service.delete_project(db, id)
 