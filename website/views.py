from django.contrib import messages
from django.contrib.auth import login, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django_daraja.mpesa.core import MpesaClient

from website.models import PersonalInfo


# Create your views here.
def index(request):
    return render(request, 'index.html')

def contact(request):
    return render(request, 'contact.html')

def about(request):
    return render(request, 'about.html')

def signup(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        middle_name = request.POST.get('middle_name')
        gender = request.POST.get('gender')
        residence = request.POST.getlist('residence')
        marital_status = request.POST.get('marital_status')

        PersonalInfo.objects.create(
            first_name=first_name,
            last_name=last_name,
            middle_name=middle_name,
            gender=gender,
            residence=residence,
            marital_status=marital_status
        )
    return render(request, 'signup.html')

def gallery(request):
    return render(request, 'gallery.html')

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        User.objects.create_user(
            username=username,
            password=password
        )
        return redirect('login')
    return render(request, 'register.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(
            request,
            username=username,
            password=password
        )
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html')
    return render(request, 'login.html')

@login_required
def dashboard(request):
    people = PersonalInfo.objects.all()
    return render(request, 'dashboard.html', {'people': people})

def delete(request, id):
    person = get_object_or_404(PersonalInfo, id=id)
    try:
        person.delete()
        messages.success(request, "Person deleted successfully")
    except Exception as e:
        messages.error(request, "Person not deleted")
    return redirect('dashboard')

def update(request, id):
    person = get_object_or_404(PersonalInfo, id=id)
    if request.method == 'POST':
        person.first_name = request.POST['first_name']
        person.last_name = request.POST['last_name']
        person.middle_name = request.POST['middle_name']
        person.gender = request.POST['gender']
        person.residence = request.POST.getlist('residence')
        person.marital_status = request.POST['marital_status']
        person.save()
        messages.success(request, "Person updated successfully")
        return redirect('dashboard')
    return render(request, 'update.html',{'person': person})

def mpesaapi(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        amount = int(request.POST.get('amount'))

        client = MpesaClient()
        account_reference = 'EMOBILIS'
        transaction_desc = 'Payment for school fees'
        callback_url = 'https://example.com/callback/'

        response = client.stk_push(phone, amount, account_reference, transaction_desc, callback_url)
        res_disc = response.json()
        return JsonResponse({"message":'STK push sent! Check your Phone', "response": res_disc})
    return render(request, 'payment_form.html')