from django.db import models

# Create your models here.

class School(models.Model):
    sn=models.CharField(max_length=100,primary_key=True)
    sp=models.CharField(max_length=100)


