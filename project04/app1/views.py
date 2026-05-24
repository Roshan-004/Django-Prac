from django.shortcuts import render

# Create your views here.
def conditions(request):
    d = {'name': 'Roshan', 'age': 21}
    return render(request,'conditions.html',d)