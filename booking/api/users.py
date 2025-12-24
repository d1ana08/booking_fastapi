from fastapi import APIRouter, Depends, HTTPException
from booking.database.models import Userprofile
from booking.database.schema import UserProfileOutSchema, UserProfileInputSchema
from booking.database.db import SessionLocal
from sqlalchemy.orm import Session
from typing import List


user_router = APIRouter(prefix='/users', tags=['UserProfile'])



async def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@user_router.get('/', response_model=List[UserProfileOutSchema])
async def list_user(db: Session = Depends(get_db)):
    return db.query(Userprofile).all()


@user_router.post('/', response_model=UserProfileOutSchema)
async def create_user(user: UserProfileInputSchema, db: Session = Depends(get_db)):
    user_db = Userprofile(**user.dict())
    db.add(user_db)
    db.commit()
    db.refresh(user_db)
    return user_db

@user_router.get('/{user_id}/', response_model=UserProfileOutSchema)
async def detail_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(Userprofile).filter(Userprofile.id==user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail='Мындай id жок')

    return user


@user_router.put('/{user_id}/', response_model=dict)
async def update_user(user_id: int, user: UserProfileInputSchema,
                          db: Session = Depends(get_db)):
    user_db = db.query(Userprofile).filter(Userprofile.id==user_id).first()
    if not user_db:
        raise HTTPException(status_code=400, detail='Мындай UserProfile жок')

    for user_key, user_value in user.dict().items():
        setattr(user_db, user_key, user_value)

    db.commit()
    db.refresh(user_db)
    return {'message': 'UserProfile озгорулду'}

@user_router.delete('/{user_id}/', response_model=dict)
async def delete_user(user_id: int, db: Session = Depends(get_db)):
    user_db = db.query(Userprofile).filter(Userprofile.id == user_id).first()
    if not user_db:
        raise HTTPException(status_code=400, detail='Мындай UserProfile жок')

    db.delete(user_db)
    db.commit()
    return {'massege': 'UserProfile удален'}

