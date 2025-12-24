from fastapi import APIRouter, Depends, HTTPException
from booking.database.models import Rating
from booking.database.schema import RatingOutSchema, RatingInputSchema
from booking.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


rating_router = APIRouter(prefix='/rating', tags=['Rating'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@rating_router.post('/', response_model=RatingOutSchema)
async def create_rating(rating: RatingInputSchema, db: Session = Depends(get_db)):
    rating_db = Rating(**rating.dict())
    db.add(rating_db)
    db.commit()
    db.refresh(rating_db)
    return rating_db


@rating_router.get('/', response_model=List[RatingOutSchema])
async def list_rating(db: Session = Depends(get_db)):
    return db.query(Rating).all()


@rating_router.get('/{rating_id}/', response_model=RatingOutSchema)
async def detail_rating(rating_id: int, db: Session = Depends(get_db)):
    rating = db.query(Rating).filter(Rating.id==rating_id).first()
    if not rating:
        raise HTTPException(status_code=400, detail='Мындай rating жок')

    return rating

@rating_router.put('/{rating_id}/', response_model=dict)
async def update_rating(rating_id: int, rating: RatingInputSchema,
                          db: Session = Depends(get_db)):
    rating_db = db.query(Rating).filter(Rating.id==rating_id).first()
    if not rating_db:
        raise HTTPException(status_code=400, detail='Мындай rating жок')

    for rating_key, rating_value in rating.dict().items():
        setattr(rating_db, rating_key, rating_value)

    db.commit()
    db.refresh(rating_db)
    return {'message': 'rating озгорулду'}

@rating_router.delete('/{rating_id}/', response_model=dict)
async def delete_rating(rating_id: int, db: Session = Depends(get_db)):
    rating_db = db.query(Rating).filter(Rating.id == rating_id).first()
    if not rating_db:
        raise HTTPException(status_code=400, detail='Мындай rating жок')

    db.delete(rating_db)
    db.commit()
    return {'massege': 'rating удален'}