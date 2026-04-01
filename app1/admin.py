from django.contrib import admin
from app1.models import School,Student
from django.contrib.auth.models import User

# Register your models here.
admin.site.register(School)
admin.site.register(Student)