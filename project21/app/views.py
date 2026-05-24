from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
from app.forms import *
from app.models import * 
def i_topic_mf(request):
    etmfo = TopicModelForm()
    d = {'etmfo':etmfo}
    if request.method == 'POST':
        tmfdo = TopicModelForm(request.POST)
        if tmfdo.is_valid():
            tmfdo.save()
            return HttpResponse('Created')
        else:
            return HttpResponse('invalid')
    return render(request,'i_topic_mf.html',d)
def i_web_mf(request):
    ewmfo = WebpageModelForm()
    d = {'ewmfo':ewmfo}
    if request.method == 'POST':
        wmfdo = WebpageModelForm(request.POST)
        if wmfdo.is_valid():
            wmfdo.save()
            return HttpResponse('Created')
        else:
            return HttpResponse('invalid')
    return render(request,'i_web_mf.html',d)