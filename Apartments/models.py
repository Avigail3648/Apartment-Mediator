from django.contrib.auth.models import AbstractUser
from django.db import models
import datetime


# מודל משתמש מעודכן
class User(AbstractUser):
    phone = models.CharField(max_length=10)
    address = models.CharField(max_length=50, blank=True, null=True)
    commissionTotal = models.FloatField(default=0)
    ROLE_CHOICES = [
        ('seller', 'Seller'),
        ('buyer', 'Buyer'),
    ]
    role = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='buyer',
        blank=False,
        null=False,
    )

    def __str__(self):
        return f"{self.username}: {self.email}: {self.phone}: {self.address}: {self.commissionTotal}: {self.role}"


# מודל דירה מעודכן
class Apartment(models.Model):
    apartmentId = models.AutoField(primary_key=True)
    city = models.CharField(max_length=30, blank=False, null=False)
    price = models.FloatField(blank=False, null=False)
    neighborhood = models.CharField(max_length=30, blank=False, null=False)
    street = models.CharField(max_length=30, blank=False, null=False)
    floor = models.IntegerField(blank=False, null=False)
    numberOfRooms = models.IntegerField(blank=False, null=False)
    STATUS_CHOICES = [
        ('forSale', 'For Sale'),
        ('sold', 'Sold'),
    ]
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='forSale',
        blank=False,
        null=False,
    )
    elevator = models.BooleanField(default=False)
    isBroker = models.BooleanField(default=False)
    percent = models.IntegerField(default=0)
    userId = models.ForeignKey(User, on_delete=models.DO_NOTHING, related_name='Apartment_buyerId',
                               db_column='Apartment_buyerId',blank=False,null=False)

    def __str__(self):
        return f"City: {self.city}, Price: {self.price}, Neighborhood: {self.neighborhood}, Street: {self.street}"


# מודל בקשה מעודכן
class Inquiry(models.Model):
    inquiryId = models.AutoField(primary_key=True)
    userId = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    apartmentId = models.ForeignKey(Apartment, on_delete=models.CASCADE)
    dateSent = models.DateField(default=datetime.date.today, blank=False, null=False)

    def __str__(self):
        return f"Inquiry ID: {self.inquiryId}, User: {self.userId}, Apartment: {self.apartmentId}, Date: {self.dateSent}"


class Image(models.Model):
    imageId = models.AutoField(primary_key=True)
    imageName = models.CharField(max_length=30, blank=False, null=False)
    image = models.ImageField(upload_to='apartments/', max_length=255, blank=True, null=True)
    apartmentId = models.ForeignKey(Apartment, on_delete=models.CASCADE, related_name='apartment_images')

    def __str__(self):
        return f"Image: {self.imageName}, Apartment ID: {self.apartmentId.id}"


# מודל עמלה מעודכן
class Commission(models.Model):
    commissionId = models.AutoField(primary_key=True)
    userId = models.ForeignKey(User, on_delete=models.DO_NOTHING)
    schum = models.FloatField(blank=False, null=False)

    def __str__(self):
        return f"User: {self.userId}, Commission Amount: {self.schum}"
