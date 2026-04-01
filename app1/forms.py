from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from app1.models import CustomUser

from django import forms




class SignUpForm(UserCreationForm):
    class Meta:
        model = CustomUser
        fields = ('username','email','password1','password2','first_name','last_name')

class LoginForm(forms.Form):
        username=forms.CharField(max_length=50)
        password=forms.CharField(widget=forms.PasswordInput)
from app1.models import School
class SchoolForm(forms.ModelForm):
    class Meta:
        model = School
        fields='__all__'

from app1.models import Student
class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields=['name','age','place']