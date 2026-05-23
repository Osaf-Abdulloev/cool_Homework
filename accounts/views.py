from django.shortcuts import render, redirect
from .models import *
import random
from django.contrib.auth import authenticate, login, logout
from django.core.mail import send_mail
from django.conf import settings

# Create your views here.


def sendcode(user):
    
    code = random.randint(100000, 999999)
    
    Emailconf.objects.create(user_id = user.id, code = code)
    
    try:
        send_mail(
            subject='Confirm ur password',
            message=f'''Hello mr(s) {user.username}
Welcome to our dangerous web application plz confirm ur password ==>> {code}''',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[user.email]
        )
        
    except Exception as e:
         print(e, '========================================')
    
        
def register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')
        email = request.POST.get('email')
        age = request.POST['age']
        phone = request.POST.get('phone')
        adress = request.POST.get('adress')
        img = request.FILES.get('img')
        
        if User.objects.filter(username = username).exists():
            return render(request, 'acc/register.html', context={'eror' : 'Username already exists'})
        
        if password1!=password2:
            return render(request, 'acc/register.html', context={'eror' : 'Passwords not equal'})
        
        if User.objects.filter(email = email).exists():
            return render(request, 'acc/register.html', context={'eror' : f'User with {email} already exists'})
        
        if int(age) <= 16:
            return render(request, 'acc/register.html', context={'eror' : f'You are kid, comebaback when last {16-int(age)} years'})
        
        user = User.objects.create_user(username=username, password=password1, email=email, age=age, phone = phone, adress = adress, img = img)
        
        user.is_active=False
        user.save()
        
        sendcode(user)
        return render(request, 'acc/emailconfirm.html')
    
    else:
        return render(request, 'acc/register.html')
        

def emailconfirm(request):
    if request.method == "POST":
        username = request.POST.get('username')
        code = request.POST.get('code')
        
        user = User.objects.filter(username = username).first()
        
        if not user:
            return render(request, 'acc/emailconfirm.html', context={'eror' : 'Invalid username'})
        
        if user.is_active:
            return redirect('login')
        
        ccode = Emailconf.objects.filter(user = user, code = code).first()
        
        if not ccode:
            return render(request, 'acc/emailconfirm.html', context={'eror' : 'Wrong code from email'})
        
        
        user.is_active=True
        user.save()
        ccode.delete()
        
        return redirect('login')
    
    else:
        return render(request, 'acc/emailconfirm.html')
        

def log(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(request, username = username, password = password)
        
        if not user:
            return render(request, 'acc/login.html', context={'eror' : 'wrong Username or password.'})
        
        isac = User.objects.filter(username = username, is_active = False)
        
        if isac:
            print(f'user {username} not is active')
            return render(request, 'acc/login.html', context={'eror' : 'Go and confirm your Email.'})
                
        
        
        login(request, user)   
        print(f'User {username} logined succes')  
        return redirect('home')
    
    else:
        return render(request,'acc/login.html')
    


def logoutt(request):
    logout(request)
    return redirect('home')
