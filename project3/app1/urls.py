from django.urls import path
from app1 import views
name = 'app1'
urlpatterns = [
    path('my/',views.my,name='my')
]
