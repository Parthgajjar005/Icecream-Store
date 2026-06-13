from django.db import models
# from django.utils.safestring import mark_safe
# Create your models here.
# class contect(models.Model):
#     name = models.CharField(max_length=100)
#     email = models.EmailField(max_length=100)
#     description = models.TextField()
#     phone = models.CharField(max_length=10)
#     date = models.DateField()

GENDER=[
    ("male","male"),
    ("female","female")
]
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    description = models.TextField()
    phone = models.IntegerField()
    # date = models.DateField()

    def __str__(self):
        return self.name
        
class Register(models.Model):
    First_name = models.CharField(max_length=100)
    Last_name= models.CharField(max_length=50)
    Username = models.CharField(max_length=50)
    City = models.CharField(max_length=50)
    Zip = models.IntegerField()
    State= models.CharField(max_length=50)

    def __str__(self):
        return self.Username

class user(models.Model):
    username = models.CharField(max_length=50)
    password = models.CharField(max_length=50)
    email = models.EmailField()
    phone = models.IntegerField()
    gender = models.CharField(max_length=10, choices=GENDER)
class book(models.Model):
    name = models.CharField(max_length=55)
    email = models.EmailField()
    phone = models.IntegerField()
    date = models.DateField( auto_now_add=True)
    time = models.TimeField(auto_now=True)
