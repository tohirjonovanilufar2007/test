from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .models import *
from .forms import *

def index(request):
    profiles = Profile.objects.all()
    context = {
        "profiles": profiles,

    }

    return render(request, 'index.html', context)


def userProfile(request, user_id):
    profile = Profile.objects.get(id=user_id)
    context = {
        'profile': profile
    }
    return render(request, 'profile.html', context)


def user_register(request):
    if request.method == 'POST':
        ism = request.POST.get('ism')
        username = request.POST.get('username')
        pochta = request.POST.get('pochta')
        parol1 = request.POST.get('parol1')
        parol2 = request.POST.get('parol2')

        confirm_password = False

        if parol1 == parol2:
            confirm_password = True

        if confirm_password:
            if User.objects.filter(username=username).exists():

                return redirect('user_register')
            else:
                user = User.objects.create_user(
                    username=username,
                    email=pochta,
                    password=parol1,
                    first_name=ism
                )
                user.save()
                profile = Profile.objects.create(
                    user=user,
                    username=username,
                    email=pochta
                )
                profile.save()

    return render(request, 'signup.html')


def loginuser(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('user_profile', user.profile.id)
        else:
            return redirect('login_user')
    return render(request, 'login.html')
def logoutuser(request):
    logout(request)
    return redirect('home')



def createmessage(request, recipient_id):
    recipient = Profile.objects.get(id=recipient_id)
    form = InboxForm
    if request.method == 'POST':
        form = InboxForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.sender = request.user.profile
            message.recipient = recipient
            message.save()
            return redirect('home')

    context = {
        'form': form
    }
    return render(request, 'message-form.html', context)


def viewmessage(request):
    recipient_messages = request.user.profile.received_messages.all()
    # sent_messages = request.user.profile.sent_messages.all()
    context = {
        'recipient_messages': recipient_messages,

    }

    return render(request, 'inbox.html', context)