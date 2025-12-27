from django.shortcuts import render
from datetime import datetime
from .models import Stduent

# Create your views here.
def about(request):
    return render(request,'about.html')

def home(request):
    date=datetime.now()
    name="Django Application"
    isActive=False
    lst=Stduent.objects.all()
    for i in lst :
        print(i.name," ",i.college," ",i.age," ",i.isActive)

    check=request.POST.get('check')
    if check is not None :
        isActive=True
    else: 
        isActive=False    


    data={
        "isActive":isActive,
        "name":name,
        "students":lst
    }   
    return render(request,'home.html',data)

def service(request):
    return render(request,'services.html')