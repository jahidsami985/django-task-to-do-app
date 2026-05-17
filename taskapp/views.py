from django.shortcuts import render
from django.contrib.auth.models import User
from .models import Profile
def register(request):
    #return render(request, 'register.html')
    if request.method == 'POST':
        username = request.POST.get('first_name')
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        phone = request.POST.get('phone')
        address = request.POST.get('address')
        date_of_birth = request.POST.get('date_of_birth')

        # if not all([username, first_name, last_name, password, email, phone, address, date_of_birth]):
        #     return render(request, 'register.html', {'error': 'All fields are required.'})
        
        #select * from auth_user where username=imam
        if User.objects.filter(username=username).exists():
            print("Username already exists:", username)
            return render(request, 'register.html', {'error': 'Username already exists.'})
        
        

        user11 = User.objects.create_user(username=username, password=password,
                                         email=email, first_name=first_name, 
                                         last_name=last_name)
        Profile.objects.create(
            username=user11,
            phone=phone,
            address=address,
            date_of_birth=date_of_birth
        )


        # Here you would typically save the user to the database
        return render(request, 'profile/register.html', {'message': 'User registered successfully!'})
    else:
        return render(request, 'profile/register.html')
    
def login_view(request):
    # Temporary placeholder view
     return render(request, 'profile/register.html') 


def dashboard(request):
    return render(request, 'profile/dashboard.html')


def logout_view(request):
    return render(request, 'profile/register.html')