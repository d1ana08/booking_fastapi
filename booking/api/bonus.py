from fastapi import APIRouter, Depends, HTTPException
from booking.database.models import Bonus
from booking.database.schema import BonusOutSchema, BonusInputSchema
from booking.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


bonus_router = APIRouter(prefix='/bonus', tags=['Bonus'])


async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@bonus_router.post('/', response_model=BonusOutSchema)
async def create_bonus(bonus: BonusInputSchema, db: Session = Depends(get_db)):
    bonus_db = Bonus(**bonus.dict())
    db.add(bonus_db)
    db.commit()
    db.refresh(bonus_db)
    return bonus


@bonus_router.get('/', response_model=List[BonusOutSchema])
async def list_bonus(db: Session = Depends(get_db)):
    return db.query(Bonus).all()


@bonus_router.get('/{bonus_id}/', response_model=BonusOutSchema)
async def detail_bonus(bonus_id: int, db: Session = Depends(get_db)):
    bonus = db.query(Bonus).filter(Bonus.id==bonus_id).first()
    if not bonus:
        raise HTTPException(status_code=400, detail='Мындай bonus жок')

    return bonus

@bonus_router.put('/{bonus_id}/', response_model=dict)
async def update_bonus(bonus_id: int, bonus: BonusInputSchema,
                          db: Session = Depends(get_db)):
    bonus_db = db.query(Bonus).filter(Bonus.id==bonus_id).first()
    if not bonus_db:
        raise HTTPException(status_code=400, detail='Мындай bonus жок')

    for bonus_key, bonus_value in bonus.dict().items():
        setattr(bonus_db, bonus_key, bonus_value)

    db.commit()
    db.refresh(bonus_db)
    return {'message': 'bonus озгорулду'}

@bonus_router.delete('/{bonus_id}/', response_model=dict)
async def delete_bonus(bonus_id: int, db: Session = Depends(get_db)):
    bonus_db = db.query(Bonus).filter(Bonus.id == bonus_id).first()
    if not bonus_db:
        raise HTTPException(status_code=400, detail='Мындай bonus жок')

    db.delete(bonus_db)
    db.commit()
    return {'massege': 'bonus удален'}