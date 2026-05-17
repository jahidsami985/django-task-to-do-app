from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Profile
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def register(request):

    if request.method == 'POST':

        username = request.POST.get('first_name')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        date_of_birth = request.POST.get('date_of_birth')
        image = request.FILES.get('image')

        # check username exists
        if User.objects.filter(username=username).exists():
            return render(request, 'profile/register.html', {
                'error': 'Username already exists'
            })

        # create user
        user11 = User.objects.create_user(
            username=username,
            password=password,
            email=email,
            first_name=first_name,
            last_name=last_name
        )

        # create profile
        Profile.objects.create(
            user=user11,
            phone=phone,
            address=address,
            date_of_birth=date_of_birth,
            image=image
        )

        return render(request, 'profile/register.html', {
            'message': 'User registered successfully'
        })

    return render(request, 'profile/register.html')


def login_view(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        try:
                profile = Profile.objects.get(phone=phone)
                user = authenticate(username=profile.username.username, password=password)
                if user:
                    login(request, user)
                    return redirect('dashboard')
                else:
                    return render(request, 'login.html', {'error': 'Invalid credentials.'})
    
        except Profile.DoesNotExist:
                return render(request, 'login.html', {'error': 'Phone number not found.'})
           
    return render(request, 'login.html')

        



def logout_view(request):
    return render(request, 'profile/register.html')

def user_list(request):
    users = User.objects.all()
    return render(request, 'profile/user_list.html', {'users': users})

def logout_view(request):  
    logout(request)
    return HttpResponse("Logout successful!")

@login_required
def dashboard(request):

    return HttpResponse("welcome to our dashboard")
    