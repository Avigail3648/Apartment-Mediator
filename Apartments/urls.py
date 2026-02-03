from django.contrib import admin
from django.urls import path
from . import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("register", views.Register, name='register'),
    path("login", views.Login, name='login'),
    path("addapartment", views.AddApartment, name='addapartment'),
    path("home", views.Home, name='home'),
    path("apartments", views.Apartments, name='apartments'),
    path("create_inquiry/", views.CreateInquiry, name='create_inquiry'),
    path("my_apartments", views.MyApartments, name='my_apartments'),
    path("view_my_inquiries", views.viewMyInquiries, name='view_my_inquiries'),
    path("delete_apartment/<int:apartment_id>/", views.DeleteApartment, name='delete_apartment'),
    path("logout", views.Logout, name='logout'),

]
