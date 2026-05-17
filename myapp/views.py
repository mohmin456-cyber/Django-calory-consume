from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required


def registerPage(req):
    if req.method == 'POST':
        form = RegisterForm(req.POST)
        if form.is_valid():
            form.save()
            
            return redirect('login')
        
    form = RegisterForm()

    context ={
        'form': form,
        'title': 'Register Form',
        'btn': 'Register'
    }
        
    return render(req, 'register.html', context)


def loginPage(req): 
    if req.method == 'POST':

        form = LoginForm(req.POST)
        if form.is_valid():
            form = form.get_user()
            login(req, form)

            return redirect('dashboard')
        
    form = LoginForm()

    context ={
        'form': form,
        'title': 'Login Form',
        'btn': 'Login'
    }
        
    return render(req, 'login.html', context)


def logoutPage(req):
    logout(req)
    return redirect('login')

@login_required
def dashboardPage(req):

    user = ProfileUpdateModel.objects.get(user=req.user)

    take_bmr = user.bmr
    consume = CaloryModel.objects.filter(user=req.user).aaggregate(total_calory=sum('calory'))['total_calory'] or 0

    need_calory = take_bmr - consume

    context ={
        'bmr': round(take_bmr,2),
        'consume': consume,
        'need_calory': need_calory
    }
    return render(req, 'dashboard.html', context)

@login_required
def profileupdatePage(req):

    try:
        user = req.user.profile
    except ProfileUpdateModel.DoesNotExist:
        user = ProfileUpdateModel.objects.create(user=req.user)

    if req.method == 'POST':
        form = ProfileUpdateForm(req.POST, instance=user)
        if form.is_valid():
            data = form.save(commit=False)
            if data.gender == 'Male':
                data.bmr = 66.47+(13.75*data.weight)+(5.003*data.height)-(6.755*data.age)
            else:
                data.bmr = 655.1+(9.563*data.weight)+(1.850*data.height)-(4.676*data.age)

            data.save()

            return redirect('dashboard')

    form = ProfileUpdateForm(instance=user)

    context ={
        'form': form,
        'title': 'Profile Update',
        'btn': 'Update'
    }
    return render(req, 'profileupdate.html', context)   


@login_required 
def caloryPage(req):

    if req.method == 'POST':
        form = CaloryForm(req.POST)
        if form.is_valid():
            data = form.save(commit=False)
            data.user = req.user
            data.save() 

            return redirect('dashboard')
        
    form = CaloryForm()
    context ={
        'form': form,
        'title': 'Calory Update',
        'btn': 'Save'
    }
    return render(req, 'calory.html', context)






            
            
            

        
