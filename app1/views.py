from django.shortcuts import render,redirect
from django.views import View
from .forms import SignUpForm, LoginForm, SchoolForm, StudentForm
from app1.models import School

from .models import Student


# Create your views here.
class Home(View):
    def get(self, request):
        return render(request, 'home.html')

class Register(View):
    def post(self, request):
        form_instance = SignUpForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)
            form_instance.save()

        return redirect('app1:home')



    def get(self, request):
        form_instance=SignUpForm()
        context = {'form':form_instance}
        return render(request, 'register.html',context)
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
class Login(View):
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            print(data)

            u=data['username']
            p=data['password']
            user=authenticate(username=u,password=p)
            if user and user.is_superuser == True:
                login(request,user)
                return redirect('app1:home')
            elif user and user.is_superuser == False:
                login(request,user)
                return redirect('app1:viewschool')
            else:
                messages.error(request,'Invalid user credentials')
                return redirect('app1:login')

    def get(self, request):
        form_instance=LoginForm()
        context = {'form':form_instance}
        return render(request, 'login.html',context)
class AddSchool(View):
    def get(self, request):
        form_instance = SchoolForm()
        context = {'form':form_instance}

        return render(request, 'addschool.html',context)

    def post(self, request):
        print(request.POST)
        form_instance = SchoolForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('app1:home')

class ViewSchool(View):
    def get(self, request):
        s=School.objects.all()
        context={'schools':s}
        return render(request, 'viewschool.html',context)

class SchoolDetail(View):
    def get(self, request,i):
        s=School.objects.get(id=i)
        can_join=True # current user is not joined in any school
        is_student=False # assuming particular user is not joined in particular school
        u=request.user
        try:
            stu=Student.objects.get(user=u)
            can_join=False

            if stu.school==s:
                is_student=True
        except:
            pass
        context={'school':s,'can_join':can_join,'is_student':is_student}

        return render(request, 'schooldetail.html',context)

class StudentJoin(View):
    def get(self, request,i):
        form_instance = StudentForm()
        context = {'form':form_instance}
        return render(request, 'studentjoin.html',context)

    def post(self, request,i):
        form_instance = StudentForm(request.POST)
        if form_instance.is_valid():
            student=form_instance.save(commit=False)
            #user
            u=request.user
            student.user=u

            s=School.objects.get(id=i)
            student.school=s
            student.save()
            return redirect('app1:viewschool')
class StudentLeave(View):
    def get(self, request):

        u=request.user
        stu=Student.objects.get(user=u)
        stu.delete()
        return redirect('app1:viewschool')




class Logout(View):
    def get(self, request):
        logout(request)
        return redirect('app1:login')