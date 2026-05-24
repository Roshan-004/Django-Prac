from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
from django.db.models import *
from django.db.models.functions import *
# Create your views here.
def insert_emp(request):
    ldo=Dept.objects.filter(did=did)
    if ldo:
        do=ldo[0]
        empid=int(input())
        empname=input()
        empjob=input()
        empsal=int(input())
        hiredate=input()
        comm=input()
        if comm:
            comm=int(comm)
        else:
            comm=none
        mgr=input()
        if mgr:
            lmo=Emp.objects.filter(empno=int(mgr))
            if lmo:
                mo=lmo[0]
            else:
                mo=none
        else:
            mo=none
        tep=Emp.objects.get_or_create(did=did,eid=empid,ename=empname,ejob=empjob,esal=empsal,MGR=lmo,comm=comm,hdate=hiredate)
        if tep:
            return HttpResponse('present')
        else:
            return HttpResponse('not present')
    else:
        print('none')

def display_dept(request):
    return render(request,'display_dept.html')

def display_emp(request):
    return render(request,'display_emp.html')

def emp_dept(request):
    #qledo = Emp.objects.select_related('did').all()
    qledo = Emp.objects.all()
    #qledo = Emp.objects.filter(esal__gte=2000)
    #qledo = Emp.objects.filter(did__dname='Accounting')
    #qledo = Emp.objects.select_related('did').filter(MGR = 1)
    #qledo = Emp.objects.select_related('did').filter(MGR__esal__gt=2000)
    d = {'qledo':qledo}
    return render(request,'emp_dept.html',d)

def emp_mgr(request):
    qlemo = Emp.objects.select_related('MGR').all()
    #qlemo = Emp.objects.select_related('MGR').filter(MGR__esal__gt = 2000)
    #qlemo = Emp.objects.select_related('MGR').filter(MGR__ename = 'smith')
    d = {'qlemo':qlemo}
    return render(request,'emp_mgr.html',d)

def mempd(request):
    qlemd = Emp.objects.filter(ename='Ravi').update(ejob='Accountant')
    qlemd = Emp.objects.select_related('did','MGR').all()
    #qlemd = Emp.objects.select_related('did','MGR').filter(did__dname='Research')
    #qlemd = Emp.objects.select_related('did','MGR').filter(MGR__ename='smith')
    #qlemd = Emp.objects.select_related('did','MGR').filter(ename='Alan')
    #qlemd = Emp.objects.select_related('did').filter(did__loc='Dallas')
    # print(Emp.objects.aggregate(Avg('esal')))
    # print(Emp.objects.aggregate(Avg('esal'))['esal__avg'])
    # print(Emp.objects.aggregate(avs=Avg('esal')))
    # avgsal = Emp.objects.aggregate(avs=Avg('esal'))['avs']
    # qlemd = Emp.objects.select_related('did').filter(esal__gt=avgsal)
    # data = Dept.objects.values('did').filter(dname = 'Research') 
    # print(data)
    # print(data[0])
    # print(data[0]['did'])
    # Emp.objects.filter(did=data[0]['did'])
    #qlemd = Emp.objects.select_related('did').annotate(loen=Length('ename')).filter(loen__gte=5)
    d = {'qlemd':qlemd}
    return render(request,'mempd.html',d)


def dept_emp_join(request):
    adeo = Dept.objects.prefetch_related('emp_set').all()
    #adeo = Dept.objects.prefetch_related('emp_set').filter(dname='Sales')
    #adeo = Dept.objects.prefetch_related('emp_set').filter(dname='Research')
    # adeo = Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(esal__gt=2000)))
    # adeo = Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(hdate__gt='2025-01-01')))
    # adeo = Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(MGR__esal__gt=2000)))
    # adeo = Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter(comm__gt=100)))
    # adeo = Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.all()))
    # adeo = Dept.objects.prefetch_related(Prefetch('emp_set',queryset=Emp.objects.filter()))
    
    
    d = {'adeo':adeo}
    return render(request,'dept_emp_join.html',d)