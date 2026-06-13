from django.contrib import admin
from .models import *
# Register your models here.
# class Mcontect(admin.ModelAdmin):
#     list_display = ['description','phone','date','name','email']
# admin.site.register(contect,Mcontect)

class showcontact(admin.ModelAdmin):
    list_display = ['id','description','phone','name','email']
admin.site.register(Contact,showcontact)

class myregister(admin.ModelAdmin):
    list_display = ['id','First_name','Last_name','Username','City','State','Zip']
admin.site.register(Register,myregister)

class userdetails(admin.ModelAdmin):
    list_display = ['id','username','password','email','phone','gender']
admin.site.register(user,userdetails)
class BOOK(admin.ModelAdmin):
    list_display = ['id','name','date','email','phone','time']
admin.site.register(book,BOOK)