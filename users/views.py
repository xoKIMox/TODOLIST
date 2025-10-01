from django.shortcuts import render
from django.urls import reverse_lazy
from projects.models import Projects
from users.forms import UserLoginForm , UserCreateForm, UserUpdateForm 
from django.contrib.auth import login as auth_login, logout as auth_logout 
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.views.generic import UpdateView , DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import PasswordChangeView
from users.models import User


@login_required(login_url='login')
def home(request):
    return render(request, 'base.html')

def login(request):
    if request.method == 'POST':
        form = UserLoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            auth_login(request, user)
            return redirect('list_projects') 
    else:
        form = UserLoginForm()

    return render(request, 'login.html', {'form': form})

def logout(request):
    auth_logout(request)
    return redirect('login')

def register(request):
    if request.method == 'POST':
        form = UserCreateForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreateForm()
    return render(request, 'register.html', {'form': form})


class UserProfileView(LoginRequiredMixin,DetailView):
    model = User
    template_name = 'profile.html'
    context_object_name = 'profile_user'

    def get_object(self, queryset=None):
        return self.request.user
class UserUpdateProfileView(LoginRequiredMixin, UpdateView):
    model = User
    form_class = UserUpdateForm
    template_name = 'edit_profile.html' 
    success_url = reverse_lazy('profile') 

    def get_object(self, queryset=None):
        return self.request.user
    
class UserPasswordChangeView(PasswordChangeView):
    template_name = 'password_change.html' 
    success_url = reverse_lazy('profile_view')

