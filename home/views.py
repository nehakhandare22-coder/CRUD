from django.shortcuts import render
from django.http import HttpResponse
from .data import e
from .models import Emp,student,vendor,customer
from django.contrib import messages
from  django.contrib.auth.models import User
from django.contrib import auth
def users(request):
    if request.method=='POST':
        name=request.POST['uname']
        email=request.POST['email']
        pwd=request.POST['pwd']
        if User.objects.filter(username=name).exists():
            messages.info(request,'username already exists')
            return render(request,'user.html')
        elif User.objects.filter(email=email).exists():
            messages.info(request,'email already exists')
            return render(request,'user.html')
        if len(pwd)<8 :
            messages.info(request,'password is too short')
        else:
            user=User.objects.create_user(username=name,email=email,password=pwd)
            user.save()
            messages.info(request,'signup successfully')
    
    return render(request,'user.html')
def home(request):
    if request.method=='POST':
       e=student()
       e.name=request.POST['name']
       e.branch=request.POST['branch']
       y=request.POST['year']
       e.year=int(y)
       e.save()
       data=student.objects.all()
       return render(request,'show.html',{'data':data})
    else:
        data=student.objects.all()
        return render(request,'show.html',{'data':data})
    #data=Emp.objects.all()
    #return render(request,"index.html",{'lname':['neha','shreya','advika','moni'],'dname':{'java':'1 year','python':'10 months'},'emp':e})
    #return render(request,'new-page-2.html')
        #return render(request,'show.html',{'data':data})
def addname(request):
    uname=request.POST['uname']
    return render(request,'home.html',{'uname':uname})
def deletestudent(request):
    sid=request.GET['sid']
    student.objects.get(id=sid).delete()
    data=student.objects.all()
    return render(request,'show.html',{'data':data})
def updatestud(request):
    s=student()
    sid=request.POST['sid']
    s.id=int(sid)
    s.name=request.POST['name']
    s.branch=request.POST['branch']
    s.year=request.POST['year']
    s.y=int(s.year)
    s.save()
    data=student.objects.all()
    return render(request,'show.html',{'data':data})
def searchstd(request):
    s=student()
    sid=request.POST['sid']
    try:
        data=student.objects.get(id=sid)
        return render(request,'show.html',{'data':[data]})
    except:
        messages.info(request,'user not found')
        return render(request,'show.html',{'data':[]})
def ulogin(request):
    if request.method=='POST':
        name=request.POST['uname']
        pwd=request.POST['pwd']
        user=auth.authenticate(username=name,password=pwd)
        if user is not None:
            auth.login(request,user)
            return render(request,'uhome.html')
        else:
            messages.info(request,'invalid username and password')
            return render(request,'ulogin.html')
    else:
        return render(request,'ulogin.html')
def ulogout(request):
    auth.logout(request)
    messages.info(request,'loggout successfully')
    return render(request,'ulogin.html')