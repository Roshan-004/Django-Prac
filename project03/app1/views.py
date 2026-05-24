from django.shortcuts import render

# Create your views here.
def my(request):
    d = {'name':'Roshan','age':21}
    return render(request,'jinja.html',d)