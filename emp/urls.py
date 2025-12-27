from django.contrib import admin
from django.urls import path
from .views import *


urlpatterns = [
   path("home",home,name='home'),
   path("add-emp/",add_emp,name='addEmp'),
   path("delete-emp/<int:emp_id>",del_emp,name='delemp'),
   path("update-emp/<int:emp_id>",update_emp,name='updateEmp'),
   path("save-emp",save_update,name='saveUpdate')
]