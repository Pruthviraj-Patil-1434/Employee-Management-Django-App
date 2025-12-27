from django.db import models

# Create your models here.
class Employee(models.Model):
    name=models.CharField(max_length=20)
    age=models.IntegerField()
    department=models.CharField(max_length=20)
    phone=models.CharField(max_length=10)
    working=models.BooleanField(default=True)