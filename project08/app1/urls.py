from django.urls import path
from app1.views import *
app_name='app1'
urlpatterns=[
    path('s2/',s2,name='s2')
]