from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.contrib.auth import login, authenticate

from .forms import RegistrationForm
from .models import scUser, scUserData, scUserRaceData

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
            # SUCCESS, find more optimal way by using 'form' or 'account' to get user_id maybe?
            user = scUser.objects.get(email=form.cleaned_data.get('email'))
            user_data = scUserData(user_id=user, bio="Default")
            user_data.save()
            terran_data = scUserRaceData(user_id=user_data, race="terran")
            terran_data.save()
            protoss_data = scUserRaceData(user_id=user_data, race="protoss")
            protoss_data.save()
            zerg_data = scUserRaceData(user_id=user_data, race="zerg")
            zerg_data.save()
            return redirect('home')
        else:
            context['registration_form'] = form
    else: #GET Request
        form = RegistrationForm()
        context['registration_form'] = form
    return render(request, "register.html", context)

def home(request):
    leaderboard_list = scUserRaceData.objects.order_by("wins")[:10]
    context = {"leaderboard_list": leaderboard_list}
    return render(request, "home.html", context)

def about(request):
    return render(request, "about.html")
