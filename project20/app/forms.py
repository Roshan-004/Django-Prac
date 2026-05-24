from django import forms
from app.models import *

class Topicform(forms.Form):
    topicname = forms.CharField()
    
class Webpageform(forms.Form):
    topicname = forms.ModelChoiceField(queryset=Topic.objects.all())
    name = forms.CharField()
    url = forms.URLField()
    
class accessrecordform(forms.Form):
    name = forms.ModelChoiceField(queryset=Webpage.objects.all())
    author = forms.CharField()
    date = forms.DateField()