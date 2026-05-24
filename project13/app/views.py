from django.shortcuts import render
from app.models import *
from django.db.models.functions import *
# Create your views here.

def display_topic(request):
    qlto=Topic.objects.all()
    d = {'qlto':qlto}
    return render(request,'display_topic.html',d)


def display_webpage(request):
    # qlwo=Webpage.objects.filter(Topic_name='foot ball').update(name='ronaldo')
    # qlwo=Webpage.objects.filter(name='ronaldo').update(Topic_name='circket')
    # Webpage.objects.filter(Topic_name='circket').update(name='Dhoni')
    # fto=Webpage.objects.get(Topic_name='circket')
    # Webpage.objects.update_or_create(name='Dhoni',defaults={Topic_name=='fto'})
    # qlwo=Webpage.objects.filter(name='Dhoni').update(Topic_name='football')
    # Webpage.objects.filter(pk=4).delete()
    # qlwo=Webpage.objects.filter(pk=1).update(name='messi')
    # qlwo=Webpage.objects.filter(pk=1).update(Topic_name='foot ball')
    # fto=Webpage.objects.get(Topic_name='foot ball')
    # Webpage.objects.update_or_create(name='messi',defaults={'Topic':fto})
    qlwo=Webpage.objects.all()
    #qlwo=Webpage.objects.get(Topic_name='football')
    #qlwo=Webpage.objects.filter(Topic_name='foot ball')
    #qlwo=Webpage.objects.exclude(Topic_name='foot ball')
    #qlwo=Webpage.objects.filter(Topic_name='foot ball')[::1]
    #qlwo=Webpage.objects.filter(Topic_name='foot ball')[::-1]
    # qlwo=Webpage.objects.all().order_by('name')
    # qlwo=Webpage.objects.all().order_by('-name')
    # qlwo=Webpage.objects.all().order_by(Length('name'))
    # qlwo=Webpage.objects.all().order_by(Length('name').desc())
    d = {'qlwo':qlwo}
    return render(request,'display_webpage.html',d)


def display_access(request):
    qlao=Accessrecords.objects.all()
    qlao=Accessrecords.objects.filter(pk__in=(1,4))
    #qlao=Accessrecords.objects.filter(pk__range=(1,4))
    #qlao=Accessrecords.objects.filter(name__name__startswith='s')
    #qlao=Accessrecords.objects.filter(name__name__endswith='s')
    #qlao=Accessrecords.objects.filter(name__name__contains='s')
    #qlao=Accessrecords.objects.filter(name__name__regex='^s/w+')
    d = {'qlao':qlao}
    return render(request,'display_access.html',d)