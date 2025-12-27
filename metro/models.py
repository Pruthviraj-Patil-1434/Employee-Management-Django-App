from django.db import models

# Create your models here.
class Stduent(models.Model):
    name=models.CharField(max_length=20)
    college=models.CharField(max_length=50)
    age=models.IntegerField()
    isActive=models.BooleanField(default=False)