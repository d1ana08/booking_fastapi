from fastapi import FastAPI
from booking.api import users, country, city, bonus, hotel, rating, auth, room, bookings, review
import uvicorn
from booking.admin.setup import setup_admin

booking = FastAPI()
booking.include_router(users.user_router)
booking.include_router(country.country_router)
booking.include_router(city.city_router)
booking.include_router(bonus.bonus_router)
booking.include_router(hotel.hotel_router)
booking.include_router(rating.rating_router)
booking.include_router(auth.auth_router)
booking.include_router(room.room_router)
booking.include_router(bookings.booking_router)
booking.include_router(review.review_router)
setup_admin(booking)



if __name__ == '__main__':
    uvicorn.run(booking, host='127.0.0.1', port=8001)