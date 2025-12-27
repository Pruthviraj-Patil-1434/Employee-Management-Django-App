from django.contrib import admin
from .models import Employee
from django.db import models
# Register your models here.

class EmpAdmin(admin.ModelAdmin):
    list_display=('name','department','working','age','phone')
    list_editable=('working','age')
admin.site.register(Employee,EmpAdmin)