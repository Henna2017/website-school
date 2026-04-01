from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser


class CustomUser(AbstractUser):
    # add extra fields if needed
    pass
class School(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=100)
    principal=models.CharField(max_length=100)

    def __str__(self):
        return self.name

class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    place = models.CharField(max_length=100)
    school = models.ForeignKey(School,on_delete=models.CASCADE,related_name='students')
    user=models.OneToOneField(CustomUser,on_delete=models.CASCADE)

    def __str__(self):
        return self.name
