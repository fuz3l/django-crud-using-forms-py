
from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('', views.login, name='login'), 
    path('register/', views.register, name="register"),
    path('courses/', views.courseList, name="courses"),
    path('logincheck/', views.loginCheck, name="logincheck"),
    path('update/<int:id>/', views.updateCourse),
    path('delete/<int:id>/', views.deleteCourse),
    path('logout/', views.logout, name="logout")
]





# app urls