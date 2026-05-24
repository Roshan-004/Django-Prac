from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from app.forms import *
from django.core.mail import send_mail
# Create your views here.

def reg(request):
    eumfo = UserMF()
    epmfo = ProfileMF()
    d = {'eumfo':eumfo,'epmfo':epmfo}
    if request.method == 'POST' and request.FILES:
        umfo = UserMF(request.POST)
        pmfo = ProfileMF(request.POST,request.FILES)
        if umfo.is_valid() and pmfo.is_valid():
            mumfo = umfo.save(commit=False)
            pw = umfo.cleaned_data['password']
            mumfo.set_password(pw)
            mumfo.save()
            
            mpmfo = pmfo.save(commit=False)
            mpmfo.username = mumfo
            mpmfo.save()
            
            send_mail('Registration',
                    'Registration is success',
                    'hawkred24@gmail.com',
                    [mumfo.email],
                    fail_silently = False)
            
            return HttpResponse('Registered')
        else:
            return HttpResponse('invalid')
        
    return render(request,'reg.html',d)

def home(request):
    if request.session.get('username'):
        username = request.session.get('username')
        d = {'username':username}
        return render(request,'home.html',d)    
    return render(request,'home.html')


def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        auo = authenticate(username=username,password=password)
        if auo:
            if auo.is_active:
                login(request,auo)
                request.session['username']=username
                return HttpResponseRedirect(reverse('home'))
            else:
                return HttpResponse('in active user')
        else:
            return HttpResponse('invalid credientials')
    return render(request,'user_login.html')

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('home'))

@login_required
def display_profile(request):
    username = request.session['username']
    uo = User.objects.get(username = username)
    po = Profile.objects.get(username = uo)
    d = {'uo':uo,'po':po}
    return render(request,'display_profile.html',d)

@login_required
def change_password(request):
    if request.method == 'POST':
        np = request.POST['np']
        username = request.session['username']
        uo = User.objects.get(username = username)
        uo.set_password(np)
        uo.save()
        return HttpResponseRedirect(reverse('user_logout'))
    return render(request,'change_password.html')

def reset_password(request):
    if request.method == 'POST':
        rp = request.POST['rp']
        username = request.session['username']
        luo = User.objects.filter(username = username)
        luo.set_password(rp)
        luo.save()
        return HttpResponseRedirect(reverse('user_login'))
    return render(request,'reset_password.html')
