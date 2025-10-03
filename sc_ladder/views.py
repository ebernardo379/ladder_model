from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login, authenticate

from .forms import RegistrationForm
from .models import scUser, scUserData

# Create your views here.
def create_user(request):
    context = {}
    if request.POST:
        form = RegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            email = form.cleaned_data.get('email')
            raw_password = form.cleaned_data.get('password1')
            account = authenticate(email=email, password=raw_password)
            login(request, account)
            # Create scUserData here? Form is valid, scUser should have been created. 
            # SUCESS, find more optimal way by using 'form' or 'account' to get user_id maybe?
            user = scUser.objects.get(email=form.cleaned_data.get('email'))
            user_data = scUserData(user_id=user, bio="Default")
            user_data.save()
            return redirect('home')
        else:
            context['registration_form'] = form
    else: #GET Request
        form = RegistrationForm()
        context['registration_form'] = form
    return render(request, "login.html", context)

def home(request):
    return HttpResponse("Home screen under construction...")
