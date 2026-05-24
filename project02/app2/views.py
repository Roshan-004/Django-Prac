from django.shortcuts import render

# Create your views here.
def got(request):
    return render(request,'got.html')