from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required, permission_required
from .models import *

# Create your views here.


def erorpage(request):
    return render(request, 'erorpage.html')
    

def home(request):
    courses = Course.objects.all()
    
    return render(request, 'yni/home.html', context={'c' : courses})


@permission_required('yneversity.add_course', login_url='erorpage')
def create_course(request):
    
    gr = Group.objects.get(name = 'Teachers')
    us = gr.user_set.all()
        
    
    if request.method == "POST":
        Course.objects.create(
            name = request.POST.get('name'),
            teacher_id = request.POST.get('teacher'),
            price = request.POST.get('price'),
        )
        
        return redirect('home')
    return render(request, 'yni/create_course.html', context={'us' : us})




@permission_required('yneversity.change_course', login_url='erorpage')
def edit_course(request, pk):
    couse = get_object_or_404(Course, pk=pk)
    us = User.objects.all()
    
    if request.method == "POST":
        couse.name = request.POST.get('name')
        couse.teacher_id = request.POST.get('teacher')
        couse.price = request.POST.get('price')
        
        couse.save()
        
        return redirect('home')
    
    return render(request, 'yni/edit_course.html', context={'c' : couse, 'us' : us})


@permission_required('yneversity.delete_course', login_url='erorpage')
def delete_course(request, pk):
    couse = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        couse.delete()
        return redirect('home')
    return render(request, 'yni/delete_course.html', context={'c' : couse})
    



@permission_required('yneversity.change_course', login_url='erorpage')
def enroll_st(request):
    gr = Group.objects.get(name = 'Students')
    
    c = Course.objects.all()
    
    us = gr.user_set.all()
    
    if request.method == "POST":
        Enrollments.objects.create(
            user_id = request.POST.get('user'),
            course_id = request.POST.get('course')
        )
        
        return redirect('home')
    return render(request, 'yni/enrollst.html', context={'us' : us, 'c' : c})



def all_st(request):
    st = Enrollments.objects.select_related('user', 'course')
    
    
    
    return render(request, 'yni/allst.html', context={'st' : st})



@permission_required('yneversity.add_grade', login_url='erorpage')
def add_grade(request, pk):
    
    us = get_object_or_404(User, pk=pk)
    
    if request.method == "POST":
        Grade.objects.create(
            user_id = us.id,
            grade = request.POST.get('grade'),
            coment = request.POST.get('coment')
        )
        return redirect('all_st')
    return render(request, 'yni/add_grade.html')



@permission_required('yneversity.view_grade', login_url='erorpage')
def grade_user(request, pk):
    g = get_object_or_404(User, pk=pk)
    gr = Grade.objects.filter(user = g).all()
    
    return render(request, 'yni/user_grade.html', context={'g' : gr})


@permission_required('yneversity.change_grade', login_url='erorpage')
def delete_grade(request,pk):
    grade = get_object_or_404(Grade, pk=pk)
    if request.method == "POST":
        grade.delete()
        return redirect('all_st')
    return render(request, 'yni/deletegrade.html')




def profile(request, pk):
    user = get_object_or_404(User, pk=pk)
    
    return render(request, 'yni/profile.html', context={'us' : user})



def join(request, pk):
    course = get_object_or_404(Course, pk=pk)
    
    Enrollments.objects.create(
        user_id = request.user.id,
        course_id = course.id
    )
    
    return redirect('home')



def editprof(request, pk):
    user = get_object_or_404(User, pk=pk)
    
    if request.method == "POST":
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.age = request.POST.get('age')
        user.phone = request.POST.get('phone')
        user.adress = request.POST.get('adress')
        if request.FILES.get('img'):
            user.img = request.FILES.get('img')
        
        user.save()
        
        return redirect('profile', pk=user.pk)
    return render(request, 'yni/editprof.html', context={'us' : user})