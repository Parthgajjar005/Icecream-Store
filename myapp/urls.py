from django.contrib import admin
from django.urls import path
from myapp import views

urlpatterns = [
   path('login',views.index,name="home"),
   path('home',views.index,name="home"),
   path('',views.loginUser, name="login"),
   path('logout',views.logoutUser, name="logout"),
   path("about",views.about, name='about'),
   path("user",views.user, name='user'),
   path("Contact", views.mContact, name='Contact'),
   path("services",views.services, name='services'),
   path("register",views.register, name='register'),
    path("book",views.book1, name='book'),
   
  
]

