from django.shortcuts import render, redirect
from django.contrib.auth import logout
from .forms import SignupForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login

def home(request):
    return render(request, 'Home.html')

def about_us(request):
    return render(request, 'AboutUs.html')

def our_product(request):
    return render(request, 'Our Product.html')  # Removed the trailing comma

def spices(request):
    return render(request, 'Spices.html')

def dry_fruits(request):
    return render(request, 'Dry Fruits.html')  # Removed the trailing comma

def other_products(request):
    return render(request, 'Other Products.html')  # Removed the trailing comma

def export_corner(request):
    return render(request, 'Export Corner.html')

def contact(request):
    return render(request, 'Contact.html')

# def login(request):
#     if request.method == 'POST':
#         username = request.POST['username']
#         password = request.POST['password']
#         user = authenticate(request, username=username, password=password)
#         if user is not None:
#             login(request, user)
#             return redirect('home')  # Redirect to home page
#         else:
#             return render(request, 'login.html', {'error': 'Invalid credentials'})
#     return render(request, 'login.html')

# def signup(request):
#     if request.method == 'POST':
#         form = SignupForm(request.POST)
#         if form.is_valid():
#             form.save()  # Save the user data to the database
#             messages.success(request, "Sign up successful! Please log in.")
#             return redirect('login')  # Redirect to the login page after successful sign up
#         else:
#             # If form is not valid, display error messages
#             messages.error(request, "There were errors with your submission.")
#     else:
#         form = SignupForm()  # Create an empty form for GET request
    
#     return render(request, 'signup.html', {'form': form})

