from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.forms import *
from app.models import *

def i_topic(request):
    etdfo = Topicform()
    d = {'etdfo':etdfo}
    if request.method == 'POST':
        tdfdo = Topicform(request.POST)
        if tdfdo.is_valid():
            topicname = tdfdo.cleaned_data['topicname']
            tto = Topic.objects.get_or_create(Topic_name = topicname)
            if tto[1]:
                return HttpResponse('Topic is created')
            else:
                return HttpResponse('Topic is present')
        else:
            return HttpResponse('invalid data')
    return render(request,'i_topic.html',d)


def i_web(request):
    ewdfo = Webpageform()
    d = {'ewdfo':ewdfo}
    if request.method == 'POST':
        wdfdo = Webpageform(request.POST)
        if wdfdo.is_valid():
            wto = wdfdo.cleaned_data['topicname']
            name = wdfdo.cleaned_data['name']
            url = wdfdo.cleaned_data['url']
            two = Webpage.objects.get_or_create(Topic_name = wto, name = name, url = url)
            if two[1]:
                return HttpResponse('Topic is created')
            else:
                return HttpResponse('Topic is present')
        else:
            return HttpResponse('invalid data')
    return render(request,'i_web.html',d)

def i_acc(request):
    awdfo = accessrecordform()
    d = {'awdfo':awdfo}
    if request.method == 'POST':
        adfdo = accessrecordform(request.POST)
        if adfdo.is_valid():
            ato = adfdo.cleaned_data['topicname']
            name = adfdo.cleaned_data['name']
            url = adfdo.cleaned_data['url']
            tao = Webpage.objects.get_or_create(Topic_name = ato, name = name, url = url)
            if tao[1]:
                return HttpResponse('Topic is created')
            else:
                return HttpResponse('Topic is present')
        else:
            return HttpResponse('invalid data')
    return render(request,'i_acc.html',d)