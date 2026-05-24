from django.shortcuts import render
from django.http import HttpResponse
import datetime
# Create your views here.

def filters(request):
    dt = datetime.datetime.now()
    d = {'data':'hi this is filter class','c':10,'dt':dt}
    return render (request,'filters.html',d)



def user_d_f(request):
    d = { 'data': 'User Define Filter'}
    return render(request,'user_d_f.html',d)

def wish(request,name):
    return HttpResponse(f'Hello {name} How are you')