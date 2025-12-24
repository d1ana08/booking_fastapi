from .views import (UserprofileAdmin, CountryAdmin, RefreshTokenAdmin, CityAdmin, BonusAdmin,
                    HotelAdmin, RatingAdmin, HotelImageAdmin, ReviewAdmin, RoomAdmin, BookingAdmin)
from fastapi import FastAPI
from sqladmin import Admin
from booking.database.db import engine


def setup_admin(booking: FastAPI):
    admin = Admin(booking, engine)
    admin.add_view(UserprofileAdmin)
    admin.add_view(CountryAdmin)
    admin.add_view(RefreshTokenAdmin)
    admin.add_view(CityAdmin)
    admin.add_view(BonusAdmin)
    admin.add_view(HotelAdmin)
    admin.add_view(RatingAdmin)
    admin.add_view(HotelImageAdmin)
    admin.add_view(ReviewAdmin)
    admin.add_view(RoomAdmin)
    admin.add_view(BookingAdmin)