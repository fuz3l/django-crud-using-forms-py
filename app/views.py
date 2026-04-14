from django.shortcuts import render, redirect
from .models import Course
from django.contrib.auth.models import User
from .forms import CourseForm, RegisterForm, LoginForm


def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})


def login(request):
    form = LoginForm()
    return render(request, 'login.html', {'form': form})

def loginCheck(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']

            user = User.objects.filter(username=username, password=password)

            if user:
                return redirect('/courses/')
            else:
                return(request, 'login.html', {
                    'form':form,
                    'error': "invalid login"
                })
        return redirect('/')
    
def logout(request):
    return redirect('/')

def courseList(request):
    if request.method == "POST":
        form = CourseForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/courses/')
    else:
        form = CourseForm()

    courses = Course.objects.all()
    return render(request, "courses.html", {
        "form": form,
        "courses": courses
    })
    

def updateCourse(request, id):
        course = Course.objects.get(id=id)
        if  request.method == "POST":
            form = CourseForm(request.POST, instance=course)
            if form.is_valid():
                form.save()
                return redirect('/courses/')
        else:
                form = CourseForm(instance=course)

        return render(request, "update.html", {"form": form})
        
def deleteCourse(request, id):
    course =  Course.objects.get(id=id)
    course.delete()
    return redirect('/courses/')