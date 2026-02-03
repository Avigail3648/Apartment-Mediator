from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django import forms
from .models import User, Apartment


class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'first_name', 'last_name', 'email', 'password1', 'password2', 'phone', 'address', 'role',
                  'commissionTotal']


class AddApartmentForm(forms.ModelForm):
    class Meta:
        model = Apartment
        fields = ['city', 'price', 'neighborhood', 'street', 'floor', 'numberOfRooms', 'status', 'elevator', 'isBroker', 'percent', 'userId']
