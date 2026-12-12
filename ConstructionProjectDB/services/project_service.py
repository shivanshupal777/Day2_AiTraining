from fastapi import HTTPException, status

from sqlalchemy.exc import SQLAlchemyError

from sqlalchemy.orm import Session
 
# from config.logging_config import logger

from models.project_model import ConstructionProject

from schemas.project_schema import ProjectCreate, ProjectUpdate
 
 
def create_project(db: Session, project: ProjectCreate):

    try:

        db_project = ConstructionProject(**project.model_dump())

        db.add(db_project)

        db.commit()

        db.refresh(db_project)

        # logger.info(f"Created project with ID {db_project.project_id}")

        return db_project

    except SQLAlchemyError as e:

        db.rollback()

        # logger.error(f"Database error while creating project: {e}")

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to create project"

        )
 
 
def get_all_projects(db: Session):

    return db.query(ConstructionProject).all()
 
 
def get_project_by_id(db: Session, project_id: int):

    project = db.query(ConstructionProject).filter(

        ConstructionProject.project_id == project_id

    ).first()

    if not project:

        # logger.warning(f"Project with ID {project_id} not found")

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail=f"Project with ID {project_id} not found"

        )

    return project
 
 
def update_project(db: Session, project_id: int, project_data: ProjectUpdate):

    project = get_project_by_id(db, project_id)

    update_fields = project_data.model_dump(exclude_unset=True)
 
    try:

        for key, value in update_fields.items():

            setattr(project, key, value)

        db.commit()

        db.refresh(project)

        # logger.info(f"Updated project with ID {project_id}")

        return project

    except SQLAlchemyError as e:

        db.rollback()

        # logger.error(f"Database error while updating project {project_id}: {e}")

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to update project"

        )
 
 
def delete_project(db: Session, project_id: int):

    project = get_project_by_id(db, project_id)

    try:

        db.delete(project)

        db.commit()

        # logger.info(f"Deleted project with ID {project_id}")

        return {"message": f"Project with ID {project_id} deleted successfully"}

    except SQLAlchemyError as e:

        db.rollback()

        # logger.error(f"Database error while deleting project {project_id}: {e}")

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to delete project"

        )
 
 
def get_projects_below_50(db: Session):

    return db.query(ConstructionProject).filter(

        ConstructionProject.completion_percentage < 50

    ).all()
 