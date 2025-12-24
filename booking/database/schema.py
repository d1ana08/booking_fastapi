from pydantic import BaseModel, EmailStr
from typing import Optional
from .models import RoleChoices, StatusBookChoices
from datetime import date, datetime

class UserProfileOutSchema(BaseModel):
    id: int
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    user_image: Optional[str]
    role: RoleChoices
    password: str
    created_date: datetime


class UserProfileInputSchema(BaseModel):
    first_name: str
    last_name: str
    username: str
    email: EmailStr
    age: Optional[int]
    phone_number: Optional[str]
    user_image: Optional[str]
    password: str

class UserLoginSchema(BaseModel):
    username: str
    password: str


class CountryOutSchema(BaseModel):
    id: int
    country_image: Optional[str]
    country_name: str

class CountryInputSchema(BaseModel):
    country_image: Optional[str]
    country_name: str

class CityOutSchema(BaseModel):
    id: int
    city_image: Optional[str]
    city_name: str
    country_id: int

class CityInputSchema(BaseModel):
    city_image: Optional[str]
    city_name: str
    country_id: int


class BonusOutSchema(BaseModel):
    id: int
    bonus_image: Optional[str]
    bonus_name: str


class BonusInputSchema(BaseModel):
    bonus_image: Optional[str]
    bonus_name: str

class HotelOutSchema(BaseModel):
    id: int
    hotel_name: str
    adress: str
    hotel_stars: int
    street: str
    description: str
    owner_id: int

class HotelInputSchema(BaseModel):
    hotel_name: str
    adress: str
    hotel_stars: int
    street: str
    description: str
    owner_id: int
    bonus_id: int
    city_id: int
    country_id: int


class RatingOutSchema(BaseModel):
    id: int
    rating: int
    text: str
    created_at: datetime


class RatingInputSchema(BaseModel):
    rating: int
    text: str
    user_id: int
    hotel_id: int

class HotelImageSchema(BaseModel):
    id: int
    hotel_image: Optional[str]

class RoomOutSchema(BaseModel):
    id: int
    room_number: int
    room_description: str
    room_name: str
    room_image: Optional[str]
    price: int


class RoomInputSchema(BaseModel):
    room_number: int
    room_description: str
    room_name: str
    room_image: Optional[str]
    price: int
    room_id: int


class BookingOutSchema(BaseModel):
    id: int
    status_book: StatusBookChoices
    check_in: date
    check_out: date


class BookingInputSchema(BaseModel):
    hotel_id: int
    room_id: int
    user_id: int



class ReviewOutSchema(BaseModel):
    id: int
    rating: int
    text: str


class ReviewInputSchema(BaseModel):
    rating: int
    text: str
    hotel_id: int
    user_id: int
    room_id: int

















