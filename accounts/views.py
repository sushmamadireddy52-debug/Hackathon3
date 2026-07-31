from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.shortcuts import redirect, render

from student.models import StudentProfile


def register_view(request):
    if request.user.is_authenticated:
        return redirect('home:index')

    next_url = request.GET.get('next') or request.POST.get('next')
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            StudentProfile.objects.get_or_create(user=user)
            login(request, user)
            return redirect(next_url or 'home:index')
    else:
        form = UserCreationForm()

    return render(request, 'accounts/register.html', {
        'form': form,
        'next': next_url,
    })


def login_view(request):
    if request.user.is_authenticated:
        return redirect('home:index')

    next_url = request.GET.get('next') or request.POST.get('next')
    if request.method == 'POST':
        form = AuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            login(request, form.get_user())
            return redirect(next_url or 'home:index')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {
        'form': form,
        'next': next_url,
    })


def logout_view(request):
    logout(request)
    return redirect('home:index')
