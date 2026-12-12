from fastapi import HTTPException, status

from sqlalchemy.orm import Session

from sqlalchemy.exc import SQLAlchemyError

from models.mission_model import AstronautMission

from schemas.mission_schema import MissionCreate, MissionUpdate

# from config.logging_config import logger
 
def create_mission(db: Session, mission: MissionCreate):

    try:

        new_mission = AstronautMission(**mission.model_dump())

        db.add(new_mission)

        db.commit()

        db.refresh(new_mission)


        return new_mission

    except SQLAlchemyError as e:

        db.rollback()


        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to create mission"

        )
 
def get_all_missions(db: Session):

    try:

        return db.query(AstronautMission).all()

    except SQLAlchemyError as e:


        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to fetch missions"

        )
 
def get_active_missions(db: Session):

    try:

        return db.query(AstronautMission).filter(

            AstronautMission.mission_status == "Active"

        ).all()

    except SQLAlchemyError as e:


        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to fetch active missions"

        )
 
def get_mission_by_id(db: Session, mission_id: int):

    mission = db.query(AstronautMission).filter(

        AstronautMission.mission_id == mission_id

    ).first()

    if not mission:

        raise HTTPException(

            status_code=status.HTTP_404_NOT_FOUND,

            detail=f"Mission with id {mission_id} not found"

        )

    return mission
 
def update_mission(db: Session, mission_id: int, mission_data: MissionUpdate):

    mission = get_mission_by_id(db, mission_id)

    try:

        updates = mission_data.model_dump(exclude_unset=True)

        for key, value in updates.items():

            setattr(mission, key, value)

        db.commit()

        db.refresh(mission)
        return mission

    except SQLAlchemyError as e:

        db.rollback()

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to update mission"

        )
 
def delete_mission(db: Session, mission_id: int):

    mission = get_mission_by_id(db, mission_id)

    try:

        db.delete(mission)

        db.commit()

        return {"message": f"Mission with id {mission_id} deleted successfully"}

    except SQLAlchemyError as e:

        db.rollback()

        raise HTTPException(

            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,

            detail="Failed to delete mission"

        )
 