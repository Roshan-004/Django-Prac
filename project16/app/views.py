from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
# Create your views here.

def hforms(request):
    if request.method=="POST":
        sn=request.POST["sn"]
        sp=request.POST["sp"]
    
        TSO = School.objects.get_or_create(sn=sn,sp=sp)
        if TSO[1]:
            return HttpResponse(" School Created ")
        else:
            return HttpResponse(" School already present ")    
        
    return render(request,'hforms.html')