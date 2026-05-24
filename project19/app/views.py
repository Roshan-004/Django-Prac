from django.shortcuts import render
from django.http import HttpResponse
from app.forms import *
# Create your views here.

def contact(request):
    ecdfo = ContactForm()
    d = {'ecdfo':ecdfo}
    if request.method == 'POST':
        cdfdo = ContactForm(request.POST)
        if cdfdo.is_valid():
            return HttpResponse(str(cdfdo.cleaned_data))
        else:
            return HttpResponse("invalid data")
    return render(request,'contact.html',d)