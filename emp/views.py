from django.shortcuts import render, redirect
from .models import Employee

def home(request):

    emps=Employee.objects.all()
    return render(request, 'emp/home.html',{'emps':emps})

def add_emp(request):
    if request.method == "POST":

        ename = request.POST.get('ename')
        phone = request.POST.get('phone')
        age = request.POST.get('age')
        dept = request.POST.get('dept')
        working = request.POST.get('working')

        e = Employee()
        e.name = ename
        e.phone = phone
        e.age = age
        e.department = dept
        e.working = True if working == "on" else False

        e.save()
        return redirect('/emp/home')

    return render(request, 'emp/add_emp.html')

def del_emp(request,emp_id):
    print(emp_id)
    emp=Employee.objects.get(pk=emp_id)
    emp.delete()
    return redirect("home")

def update_emp(request,emp_id):
    emp=Employee.objects.get(pk=emp_id)    
    return render(request,'emp/update.html',{'emp':emp})

def save_update(request):
    if request.method=="POST":
        name=request.POST.get('ename')
        age=request.POST.get('age')
        phone=request.POST.get('phone')
        department=request.POST.get('dept')
        working=request.POST.get('working')
        eid=request.POST.get('eid')
        if working is None:
            working=False
        else:
            working=True

        e=Employee.objects.get(pk=eid)
        e.name=name
        e.age=age
        e.department=department
        e.phone=phone
        e.working=working
    
        e.save()
        print(e.name," ",e.phone," ",e.age," ",e.department," ",e.working)
    return redirect("home")