from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def icecream(responds):
    return HttpResponse('Black Current flavour is very good')
def chips(response):
    return HttpResponse('Bingo finger licking good')
