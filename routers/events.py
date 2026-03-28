from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud
import schemas
from database import SessionLocal

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/event")
def create_event(
    event: schemas.UserActionCreate,
    db: Session = Depends(get_db)
):
    return crud.create_user_action(db, event)

@router.get("/stats/popular")
def get_popular(db: Session = Depends(get_db)):
    return crud.get_popular_items(db)

@router.get("/stats/category")
def get_category(db: Session = Depends(get_db)):
    return crud.get_category_stats(db)

@router.get("/stats/user-actions")
def get_activity(db: Session = Depends(get_db)):
    return crud.get_user_activity(db)

@router.get("/stats/conversion")
def get_conversion(db: Session = Depends(get_db)):
    return crud.get_conversion_rate(db)

@router.get("/stats/funnel")
def get_funnel(db: Session = Depends(get_db)):
    return crud.get_funnel_stats(db)

@router.get("/recommend/{user_id}")
def recommend(user_id: int, db: Session = Depends(get_db)):
    return crud.get_recommendation(db, user_id)

@router.get("/recommend/similar-users/{user_id}")
def recommend_similar(user_id: int, db: Session = Depends(get_db)):
    return crud.get_similar_user_recommedation(db, user_id)