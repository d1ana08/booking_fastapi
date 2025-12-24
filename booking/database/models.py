from .db import Base
from sqlalchemy import Integer, String, Enum, DateTime, ForeignKey, Text, Date
from sqlalchemy.orm import Mapped, mapped_column, relationship
from typing import Optional, List
from enum import Enum as PyEnum
from datetime import datetime, date


class RoleChoices(str, PyEnum):
    client = 'client'
    owner = 'owner'

class StatusBookChoices(str, PyEnum):
    cancelled = 'cancelled'
    confirmed = 'confirmed'

class Userprofile(Base):
    __tablename__ = 'users'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    first_name: Mapped[str] = mapped_column(String(30))
    last_name: Mapped[str] = mapped_column(String(30))
    username: Mapped[str] = mapped_column(String(60), unique=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    age: Mapped[Optional[int]] = mapped_column(Integer, nullable=True)
    phone_number: Mapped[Optional[str]] = mapped_column(String)
    user_image: Mapped[Optional[str]] = mapped_column(String)
    role: Mapped[RoleChoices] = mapped_column(String, Enum(RoleChoices), default=RoleChoices.client)
    password: Mapped[str] = mapped_column(String, nullable=False)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.today)

    user: Mapped[List['Hotel']] = relationship(back_populates='owner',
                                               cascade='all, delete-orphan')
    users: Mapped[List['Rating']] = relationship( back_populates='user',
                                               cascade='all, delete-orphan')
    user_booking: Mapped[List['Booking']] = relationship(back_populates='user',
                                                         cascade='all, delete-orphan')
    user_review: Mapped[List['Review']] = relationship(back_populates='user',
                                                       cascade='all, delete-orphan')
    user_token: Mapped[List['RefreshToken']] = relationship(back_populates='token_user',
                                                            cascade='all, delete-orphan')

    def __str__(self):
        return f'{self.first_name}, {self.last_name}'


class RefreshToken(Base):
    __tablename__ = 'refresh_token'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    token_user: Mapped[Userprofile] =  relationship(Userprofile, back_populates='user_token')
    token: Mapped[str] = mapped_column(String)
    created_date: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class Country(Base):
    __tablename__ = 'country'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    country_image: Mapped[Optional[str]] = mapped_column(String)
    country_name: Mapped[str] = mapped_column(String(50), unique=True)

    city: Mapped[List['City']] = relationship(back_populates='country',
                                               cascade='all, delete-orphan')
    country: Mapped[List['Hotel']] = relationship(back_populates='country',
                                                   cascade='all, delete-orphan')


class City(Base):
    __tablename__ = 'city'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    city_image: Mapped[Optional[str]] = mapped_column(String)
    city_name: Mapped[str] = mapped_column(String(40), unique=True)

    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship(Country, back_populates='city')
    hotels: Mapped[List['Hotel']] = relationship(back_populates='city',
                                                 cascade='all, delete-orphan')

class Bonus(Base):
    __tablename__ = 'bonus'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    bonus_image: Mapped[str] = mapped_column(String)
    bonus_name: Mapped[str] = mapped_column(String(50), unique=True)

    bonuss: Mapped[List['Hotel']] = relationship(back_populates='bonus',
                                                 cascade='all, delete-orphan')


class Hotel(Base):
    __tablename__ = 'hotel'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_name: Mapped[str] = mapped_column(String(70))
    adress: Mapped[str] = mapped_column(String)
    hotel_stars: Mapped[int] = mapped_column(Integer)
    street: Mapped[str] = mapped_column(String(100))
    description: Mapped[str] = mapped_column(Text)

    owner_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    owner: Mapped[Userprofile] = relationship(Userprofile, back_populates='user')
    bonus_id: Mapped[int] = mapped_column(ForeignKey('bonus.id'))
    bonus: Mapped[Bonus] = relationship(Bonus, back_populates='bonuss')
    city_id:Mapped[int] = mapped_column(ForeignKey('city.id'))
    city: Mapped[City] = relationship(City, back_populates='hotels')
    country_id: Mapped[int] = mapped_column(ForeignKey('country.id'))
    country: Mapped[Country] = relationship(Country, back_populates='country')
    hotels: Mapped[List['Rating']] = relationship(back_populates='hotel',
                                                  cascade='all, delete-orphan')
    hotel_image: Mapped[List['HotelImage']] = relationship(back_populates='hotels',
                                                           cascade='all, delete-orphan')
    rooms: Mapped[List['Room']] = relationship(back_populates='room',
                                               cascade='all, delete-orphan')
    hotel_booking: Mapped[List['Booking']] = relationship(back_populates='hotel',
                                                          cascade='all, delete-orphan')
    review_hotel: Mapped[List['Review']] = relationship(back_populates='hotel',
                                                        cascade='all, delete-orphan')

    def __repr__(self):
        return f'{self.hotel_name}'


class Rating(Base):
    __tablename__ = 'rating'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    rating: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.today)

    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    user: Mapped[Userprofile] = relationship(Userprofile, back_populates='users')
    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotels')



class HotelImage(Base):
    __tablename__ = 'hotel_image'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    hotel_image: Mapped[Optional[str]] = mapped_column(String)

    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotels: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_image')

class Room(Base):
    __tablename__ = 'room'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    room_number: Mapped[int] = mapped_column(Integer)
    room_description: Mapped[str] = mapped_column(Text)
    room_name: Mapped[str] = mapped_column(String(100))
    room_image: Mapped[Optional[str]] = mapped_column(String)
    price: Mapped[int] = mapped_column(Integer)

    room_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    room: Mapped[Hotel] = relationship(Hotel, back_populates='rooms')
    room_booking: Mapped[List['Booking']] = relationship(back_populates='room',
                                                         cascade='all, delete-orphan')
    room_review: Mapped[List['Review']] = relationship(back_populates='room',
                                                       cascade='all, delete-orphan')


class Booking(Base):
    __tablename__ = 'booking'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    status_book: Mapped[StatusBookChoices] = mapped_column(String, Enum(StatusBookChoices), default=StatusBookChoices.confirmed,
                                                           nullable=False)
    check_in: Mapped[date] = mapped_column(Date, default=date.today)
    check_out: Mapped[date] = mapped_column(Date, default=date.today)

    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='hotel_booking')
    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped[Room] = relationship(Room, back_populates='room_booking')
    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    user: Mapped[Userprofile] = relationship(Userprofile, back_populates='user_booking')


class Review(Base):
    __tablename__ = 'review'

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    rating: Mapped[int] = mapped_column(Integer)
    text: Mapped[str] = mapped_column(Text)

    hotel_id: Mapped[int] = mapped_column(ForeignKey('hotel.id'))
    hotel: Mapped[Hotel] = relationship(Hotel, back_populates='review_hotel')

    user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
    user: Mapped[Userprofile] = relationship(Userprofile, back_populates='user_review')

    room_id: Mapped[int] = mapped_column(ForeignKey('room.id'))
    room: Mapped[Room] =  relationship(Room, back_populates='room_review')



