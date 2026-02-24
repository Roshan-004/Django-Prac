from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def captain(responds):
    return HttpResponse('Dhoni is the Captain')
def vicecaptain(responds):
    return HttpResponse('0')