from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from . models import Contact
from . forms import RegistrationForm, LoginForm

# Create your views here.

def home(request):
    if request.user.is_authenticated:
        return render(request, 'myapp/home.html')
    else:
        return redirect('login-page')

def about(request):
    return render(request, 'myapp/about.html')
    # return HttpResponse('<h1>About Page</h1>')

# def contact(request):
#     if request.GET:
#         name=request.GET.get('name')
#         email=request.GET.get('email')
#         message=request.GET.get('message')
#         context={'name':name, 'email':email, 'message':message}
#         return render(request, 'myapp/contact.html', context)
#     else:
#         return render(request, 'myapp/contact.html')

# def contact(request):
#     if request.POST:
#         name=request.POST.get('name')
#         email=request.POST.get('email')
#         message=request.POST.get('message')
#         context={'name':name, 'email':email, 'message':message}
#         return render(request, 'myapp/contact.html', context)
#     else:
#         return render(request, 'myapp/contact.html')

def contact(request):
    if request.POST:
        cont=Contact()
        cont.name=request.POST.get('name')
        cont.email=request.POST.get('email')
        cont.message=request.POST.get('message')
        try:
            cont.save()
            messages.success(request, 'Your message send successfully')
        except Exception as e:
            messages.error(request, 'Your message not send successfully')
        return render(request, 'myapp/contact.html')
    else:
        return render(request, 'myapp/contact.html')
    
def userReg(request):
    if request.POST:
        form=RegistrationForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, 'Your registration is successfull')
                return redirect("user-reg")
            except Exception as e:
                messages.error(request, 'Your registration is not successfull')
    else:
        form=RegistrationForm()
    return render(request, "myapp/userRegistration.html", {"form":form})


def userLogin(request):
    if request.method=="POST":
        username=request.POST.get('username')
        password=request.POST.get('password')
        user=authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home-page')
        else:
            messages.error(request, 'Invalid username or password')
            form=LoginForm()
    else:
        form=LoginForm()
    return render(request, "myapp/userLogin.html", {"form":form})

def userLogout(request):
    logout(request)
    return redirect('login-page')
