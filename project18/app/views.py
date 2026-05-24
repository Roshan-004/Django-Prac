from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
# Create your views here.


def i_topic(request):
    if request.method=="POST":
        tn = request.POST['tn']
        ITN = Topic.objects.get_or_create(Topic_name=tn)
        if ITN [1]:
            return HttpResponse("created")
        else:
            return HttpResponse("already there")
    return render(request,"i_topic.html")


def i_web(request):
    ATO = Topic.objects.all()
    d={'ATO':ATO}
    if request.method=="POST":
        tn = request.POST.get('tn')
        name = request.POST['name']
        url = request.POST['url']
        ITN = Topic.objects.get(Topic_name=tn)
        IWN = Webpage.objects.get_or_create(Topic_name=ITN,name=name,url=url)
        if IWN [1]:
            return HttpResponse("created")
        else:
            return HttpResponse("already there")
    return render(request,'i_web.html',d)


def select_multiple(request):
    ATO = Topic.objects.all()
    d={'ATO':ATO}
    if request.method=='POST':
            ltn = request.POST.getlist('ltn')
            print(ltn)
            wqs = Webpage.objects.none()
            for tn in ltn:
                wqs= wqs | Webpage.objects.filter(Topic_name__Topic_name = tn)
            d1={'wqs':wqs}
            print(d1)
            return render(request,'display_web.html',d1)
    return render(request,'select_multiple.html',d)

def checkbox(request):
    ATO = Topic.objects.all()
    d={'ATO':ATO}
    return render(request,'checkbox.html',d)


