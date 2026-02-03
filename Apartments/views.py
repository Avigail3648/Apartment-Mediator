from arrow import now
from django.http import HttpResponseForbidden
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import login, authenticate, logout
from .models import Apartment, Inquiry, Image, User, Commission
from .forms import RegisterForm, AddApartmentForm
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm


def Register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            next_url = request.GET.get('next', 'login')
            return redirect(next_url)

    form = RegisterForm()
    return render(request, 'Register.html', {'form': form})


def Login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                next_url = request.GET.get('next', 'home')
                return redirect(next_url)
        else:
            next_url = request.GET.get('next', 'register')
            return redirect(next_url)

    form = AuthenticationForm()
    return render(request, 'Login.html', {'form': form})


def Home(request):
    return render(request, 'Home.html')


def AddApartment(request):
    if request.method == "POST":
        form = AddApartmentForm(request.POST, request.FILES)
        if form.is_valid():
            apartment = form.save()
            # apartment.save()

            images = request.FILES.getlist('images')
            for image_file in images:
                Image.objects.create(image=image_file, apartmentId=apartment)

            return redirect('apartments')
    else:
        form = AddApartmentForm()

    return render(request, 'AddApartment.html', {'form': form})


def Apartments(req):
    city_filter = req.GET.get('city')
    if city_filter:
        Apartments = Apartment.objects.filter(city__icontains=city_filter)
    else:
        Apartments = Apartment.objects.all()
    return render(req, 'Apartments.html', {'Apartments': Apartments})




def CreateInquiry(request):
    if request.method == 'POST':
        apartment_id = request.POST.get('apartmentId')
        user = request.user
        if user.is_authenticated:
            apartment = Apartment.objects.get(apartmentId=apartment_id)
            inquiry = Inquiry.objects.create(
                dateSent=now().date(),
                apartmentId=apartment,
                userId=user
            )
            inquiry.save()
            messages.success(request, 'The request was sent successfully!')
            next_url = request.GET.get('next', 'apartments')

            return redirect(next_url)
    else:
        return render(request, 'Apartments.html')

def MyApartments(req):
    MyApartments = Apartment.objects.filter(userId=req.user)
    MyCommission = Commission.objects.filter(userId=req.user)
    commissionTotal=0
    for commission in MyCommission:
        commissionTotal = commissionTotal + commission.schum
    MyApartments.commissionTotal=commissionTotal
    for apartment in MyApartments:
        if apartment.status == "sold":
            apartment.profit = (apartment.percent / 100) * apartment.price
            req.user.commissionTotal = commissionTotal
            req.user.save()
        else:
            apartment.profit = None
    return render(req, 'MyApartments.html', {'MyApartments': MyApartments})

def viewMyInquiries(request):
    if request.method == 'POST':
        action = request.POST.get('action')
        apartment_id = request.POST.get('apartmentId')
        new_status = request.POST.get('status')
        apartment = Apartment.objects.get(apartmentId=apartment_id)
        if action == 'save_changes':
            apartment.status = new_status
            apartment.save()
            if new_status == 'sold':
                Commission.objects.create(userId=request.user, schum=(apartment.percent / 100) * apartment.price)
            messages.success(request, 'Status updated successfully!')
            return redirect('my_apartments')
        elif action == 'view_inquiries':
            if request.user.is_authenticated:
                inquiries = Inquiry.objects.filter(apartmentId=apartment_id)
                userInquiries = [inquiry.userId for inquiry in inquiries]
                return render(request, 'MyInquiries.html', {'userInquiries': userInquiries})
    return redirect('my_apartments')

def DeleteApartment(request, apartment_id):
    try:
        apartment = Apartment.objects.get(apartmentId=apartment_id)
        if request.user == apartment.userId:  # בדוק אם המשתמש הוא בעל הדירה
            apartment.delete()
            messages.success(request, 'הדירה נמחקה בהצלחה!')
        else:
            return HttpResponseForbidden("אין לך הרשאה למחוק דירה זו.")
    except Apartment.DoesNotExist:
        messages.error(request, 'דירה זו לא נמצאה.')
    return redirect('my_apartments')

def Logout(request):
    logout(request)
    return redirect('home')
