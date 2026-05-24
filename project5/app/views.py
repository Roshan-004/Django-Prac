from django.shortcuts import render

# Create your views here.
def admin1(request):
    return render(request,'admin1.html')
def client(request):
    return render(request,'client.html')