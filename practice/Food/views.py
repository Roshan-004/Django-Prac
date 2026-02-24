from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Briyani(responds):
    return HttpResponse('Briyani one full bucket')
def Desert(responds):
    return HttpResponse('Jamun is a premium desert')
