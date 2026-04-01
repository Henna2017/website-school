"""
URL configuration for schoolapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1 import views
app_name = 'app1'

urlpatterns = [
    path('',views.Home.as_view(),name='home'),
    path('register',views.Register.as_view(),name='register'),
    path('login',views.Login.as_view(),name='login'),
    path('addschool',views.AddSchool.as_view(),name='addschool'),
    path('viewschool',views.ViewSchool.as_view(),name='viewschool'),
    path('logout',views.Logout.as_view(),name='logout'),
    path('schooldetail/<int:i>',views.SchoolDetail.as_view(),name='detail'),
    path('studentjoin/<int:i>',views.StudentJoin.as_view(),name='studentjoin'),
    path('studentleave>',views.StudentLeave.as_view(),name='studentleave'),
]
