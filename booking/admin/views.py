from booking.database.models import (Userprofile, RefreshToken, Country, City, Bonus, Hotel, Rating,
                                     HotelImage, Room, Booking, Review)
from sqladmin import ModelView



class UserprofileAdmin(ModelView, model = Userprofile):
    column_list = [Userprofile.first_name, Userprofile.last_name]

class RefreshTokenAdmin(ModelView, model = RefreshToken):
    column_list = [RefreshToken.id, RefreshToken.token_user]

class CountryAdmin(ModelView, model = Country):
    column_list = [Country.country_name]

class CityAdmin(ModelView, model = City):
    column_list = [City.city_name]

class BonusAdmin(ModelView, model = Bonus):
    column_list = [Bonus.bonus_name]

class HotelAdmin(ModelView, model = Hotel):
    column_list = [Hotel.hotel_name]

class RatingAdmin(ModelView, model = Rating):
    column_list = [Rating.rating, Rating.text]

class HotelImageAdmin(ModelView, model = HotelImage):
    column_list = [HotelImage.hotel_image]

class RoomAdmin(ModelView, model = Room):
    column_list = [Room.room_name, Room.room_number]

class BookingAdmin(ModelView, model = Booking):
    column_list = [Booking.status_book, Booking.id]

class ReviewAdmin(ModelView, model = Review):
    column_list = [Review.id, Review.text]