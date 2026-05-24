from django.db import models

# Create your models here.

class Dept(models.Model):
    did=models.IntegerField(max_length=1000, primary_key=True)
    dname=models.CharField(unique=True)
    loc=models.CharField()
    
    def __str__(self):
        return self.dname
class Emp(models.Model):
    did=models.ForeignKey(Dept,on_delete=models.CASCADE)
    eid=models.IntegerField(primary_key=True)
    ename=models.CharField()
    ejob=models.CharField()
    esal=models.DecimalField(max_digits=10,decimal_places=2)
    MGR=models.ForeignKey('self',on_delete=models.SET_NULL,null=True,blank=True)
    comm=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    hdate=models.DateField(auto_now_add=True)
    def __str__(self):
        return self.ename
class Salgrade(models.Model):
    grade=models.IntegerField()
    lowsal=models.DecimalField(max_digits=10,decimal_places=2)
    highsal=models.DecimalField(max_digits=10,decimal_places=2)
    


