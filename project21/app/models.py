from django.db import models
from django.core.validators import *
from django.forms import ValidationError

# Create your models here.

def check_for_a(value):
    if value.lower().startswith('a'):
        raise ValidationError('started with a')


class Topic(models.Model):
    Topic_name = models.CharField(max_length=100,primary_key=True)
    def __str__(self):
        return self.Topic_name
class Webpage(models.Model):
    Topic_name = models.ForeignKey(Topic,on_delete=models.CASCADE)
    name= models.CharField(max_length= 100, validators = [check_for_a])
    url= models.URLField()
    email = models.EmailField(default = 'hi@gmail.com')
    mobile = models.CharField(max_length = 10, validators = [RegexValidator('[6-9]\d{9}')],default = 9645586702)
    def __str__(self):
        return self.name
class Accessrecords(models.Model):
    name = models.ForeignKey(Webpage,on_delete=models.CASCADE)
    author = models.CharField()
    date = models.DateField()