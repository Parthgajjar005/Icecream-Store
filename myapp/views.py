from django.shortcuts import render, HttpResponse,redirect
from .models import Contact,Register,book
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import logout, authenticate, login

# Create your views here.
def index(request):
    messages.success(request, "Welcome to our page....")
    return render(request,'index.html')
#   return  HttpResponse("this is home page")
def about(request):
  return render(request,'about.html')
  # return  HttpResponse("this is about page")
def user(request):
  return render(request,'user.html')

def register(request):
  return render(request,'register.html')
  # return  HttpResponse("this is about page")

def loginUser(request):
 if request.method=="POST":
    username = request.POST.get('username')
    password = request.POST.get('password')
    # check if the user hass enterd correct credentials

    user = authenticate(username=username, password=password)
    if user is not None:
        login(request, user)
        return redirect("/")
    else:
            return render(request,'login.html')

 return render(request,'login.html')

def logoutUser(request):
    logout(request)
    # return redirect("/logout")
   
    return redirect("/")
  
def mContact(request):
  if request.method == 'POST':
   
    name = request.POST.get('name')
    email = request.POST.get('email')
    phone = request.POST.get('phone')
    description = request.POST.get('desc')
    
    Contacts = Contact(name=name,email=email,phone=phone,description=description) 
    Contacts.save()
    messages.success(request, "Your data has been submited sucessfully !.")
  return render(request,'Contect.html')


def register(request):
  if request.method == 'POST':

    First_name = request.POST.get('First_name')
    Last_name = request.POST.get('Last_name')
    Username = request.POST.get('Username')
    Zip= request.POST.get('Zip')
    State = request.POST.get('State')
    City = request.POST.get('City')
      
      # Basic validation example
    # if not all([first_name, last_name, username, zip_code, state, city]):
    #       messages.error(request, "Please fill out all fields.")
    #       return render(request, 'register.html')

    new_registration = Register(
          First_name=First_name,
          Last_name=Last_name,
          Username=Username,
          Zip=Zip,
          City=City,
          State=State
      )
    new_registration.save()
    messages.success(request, "Your data has been submitted successfully!")
  return render(request, 'register.html')
  
    
def services(request):
  return render(request,'services.html')
  
def book1(request):
  if request.method == 'POST': 
    name = request.POST.get('name')
    email = request.POST.get('email')
    phone = request.POST.get('phone')
    date = request.POST.get('date')
    time = request.POST.get('time') 
    
    book_instance = book(name=name, email=email, phone=phone, date=date, time=time) 
    book_instance.save()
    messages.success(request, "Your data has been submited sucessfully !., We will contact you soon...!")
  
  return render(request,'book.html')
 


 
