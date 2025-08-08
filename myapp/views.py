from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from .forms import UserRegisterForm,OtpForm,ProductForm
from django.core.mail import send_mail
from django.core.mail import EmailMultiAlternatives
from django.template.loader import get_template
from django.template import Context
import random


def index(request):
	return render(request, 'index.html', {'title':'index'})


def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            r1 = random.randint(1000, 9999)
            request.session['simple_variable'] = r1
            form.save()
            username = form.cleaned_data.get('username')
            email = form.cleaned_data.get('email')

            htmly = get_template('Email.html')
            d = { 'username': r1 }  # Send OTP via email
            subject, from_email, to = 'Welcome', 'ronakvora47@gmail.com', email
            html_content = htmly.render(d)
            msg = EmailMultiAlternatives(subject, html_content, from_email, [to])
            msg.attach_alternative(html_content, "text/html")
            msg.send()

            messages.success(request, f'Your account has been created! You are now able to log in.')
            return redirect('otp')  # Redirect to OTP page
    else:
        form = UserRegisterForm()
    return render(request, 'register.html', {'form': form, 'title': 'Register here'})


def Login(request):
	if request.method == 'POST':

		username = request.POST['username']
		password = request.POST['password']
		user = authenticate(request, username = username, password = password)
		if user is not None:
			form = login(request, user)
			messages.success(request, f' welcome {username} !!')
			return redirect('index')
		else:
			messages.info(request, f'account done not exit plz sign in')
	form = AuthenticationForm()
	return render(request, 'login.html', {'form':form, 'title':'log in'})


def otp(request):
    if request.method == 'POST':
        otp = request.POST['otp']
        stored_otp = request.session.get('simple_variable')  # Retrieve OTP from session

        if str(otp) == str(stored_otp):
            del request.session['simple_variable']  # Clear OTP from session after verification
            return redirect('login')
        else:
            messages.error(request, 'Invalid OTP, please try again.')
            return redirect('otp')  # Stay on OTP page if OTP is incorrect
    else:
        form = OtpForm()
    return render(request, 'otp.html', {'form': form, 'title': 'OTP Input'})


def logout_view(request):
    logout(request)
    return redirect('login')



def product_view(request):
    if request.method == 'POST':
        form = ProductForm(request.POST)
        if form.is_valid():
            form.save()
    else:
        form = ProductForm()
    
    return render(request, 'product.html', {'form': form, 'title': 'Product In'})


