from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Profile
from django.contrib.auth import authenticate, login, logout
from django.http import HttpResponse
from django.shortcuts import redirect
from django.contrib.auth.decorators import login_required

def register(request):

    if request.method == 'POST':

        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        date_of_birth = request.POST.get('date_of_birth')
        image = request.FILES.get('image')
        
        # Create username from email
        username = email.split('@')[0] if email else None

        # Validate required fields
        if not username or not password or not email or not phone:
            return render(request, 'profile/register.html', {
                'error': 'Please fill in all required fields'
            })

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
            'message': 'User registered successfully. Please login now.'
        })

    return render(request, 'profile/register.html')


def login_view(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        password = request.POST.get('password')
        
        # Validate input
        if not phone or not password:
            return render(request, 'profile/login.html', {'error': 'Please enter phone and password'})
        
        # Find profile by phone (use filter to avoid MultipleObjectsReturned)
        profile = Profile.objects.filter(phone=phone).first()
        
        if profile is None:
            return render(request, 'profile/login.html', {'error': 'Phone number not found.'})
        
        # Authenticate user
        user = authenticate(username=profile.user.username, password=password)
        
        if user is not None and user.is_active:
            login(request, user)
            # Explicitly redirect to dashboard
            return redirect('dashboard')
        else:
            return render(request, 'profile/login.html', {'error': 'Invalid credentials. Check your password.'})
           
    return render(request, 'profile/login.html')

        


def user_list(request):
    users = User.objects.all()
    return render(request, 'profile/user_list.html', {'users': users})

def logout_view(request):  
    logout(request)
    return redirect('login')

@login_required
def dashboard(request):
    return render(request, 'profile/dashboard.html')
    