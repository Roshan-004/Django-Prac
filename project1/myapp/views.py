from django.shortcuts import render

# Create your views here.
def good(request):
    return render(request,'good.html')