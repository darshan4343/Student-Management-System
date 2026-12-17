from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout, update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from .forms import RegistrationForm


# User Registration
def signup(request):

    if request.method == 'POST':

        form = RegistrationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, 'Account created successfully! Please login.')

            return redirect('login')

    else:
        form = RegistrationForm()

    return render(request, 'accounts/signup.html', {'form': form})


# User Login
def user_login(request):

    if request.method == 'POST':

        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            messages.success(request, 'Login successful!')

            return redirect('student_list')

        else:
            messages.error(request, 'Invalid username or password.')

    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})


# User Logout
@login_required
def user_logout(request):

    if request.method == 'POST':

        logout(request)

        messages.success(request, 'You have logged out successfully.')

        return redirect('login')

    return redirect('student_list')


# Change Password
@login_required
def change_password(request):

    if request.method == 'POST':

        form = PasswordChangeForm(request.user, request.POST)

        if form.is_valid():

            user = form.save()

            update_session_auth_hash(request, user)

            messages.success(request, 'Password changed successfully!')

            return redirect('student_list')

    else:
        form = PasswordChangeForm(request.user)

    return render(request, 'accounts/change_password.html', {'form': form})