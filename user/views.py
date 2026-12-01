from django.shortcuts import render
from django.http import HttpResponse
from .user import UserForm 
from django.template import loader
from .models import Users
# Create your views here.

def listusers (request):
    # template = loader.get_template('userlist.html')
    # return HttpResponse(template.render())
    users = Users.objects.all()
    return render(request,'userlist.html' ,{'userlist':users})


def userhome (request):
    return HttpResponse("<h1> this is the list of user page</h1>")


def adduser(request):
    if request.method=="GET":
        userform_obj = UserForm()
        return render (request,'adduser.html',{'userform':userform_obj})
    elif request.method=="POST":
        userform_data = UserForm(request.POST)
        if userform_data.is_valid():
            fname = userform_data.cleaned_data["fname"]
            mname = userform_data.cleaned_data["mname"]
            lname = userform_data.cleaned_data["lname"]
            return render(request,'adduser_success.html',{'fname':fname,'lname':lname,'mname':mname})

def fruitlist(request):
    fruit = ["apple","grapes","cherry","papaya","orange","watermelon"]
    return render(request,'fruitlist.html',{'fruits':fruit,'i':1}) 

def userregister(request):
    if request.method == "GET":
        return render(request,'user_register.html') 
    elif request.method=="POST":
        new_user_obj=Users.objects.create(fname=request.POST.get('fname'),mname=request.POST.get('mname'),lname=request.POST.get('lname'),email=request.POST.get('email'),password=request.POST.get('password'),dob=request.POST.get('dob'),mobile=request.POST.get('mobile'),gender=request.POST.get('gender'))  
        if (new_user_obj.id>0):
            return render(request,"reg_user_success.html")   




#  iske aage chutti ho gyi thi to ye aage ka code 13 nov ka h vha tak complete karne ke baad karna 








# def login (request):
#     return render (request ,"user_login.html",{"msg":''})


# def user_loginsubmit(request):
#     if request.method =="POST":
#         email = request.POST.get("email")
#         password = request.POST.get ("password")

#         # userobj = authnticate (request,email = email,password=password)
#         userQuerySetObj = Users.objects.filter(email=email,password=password)
#         if userQuerySetObj.count()==1:
#             userobjlist = list(userQuerySetObj)
#             request.session['userid']=userobjlist[0].id
#             return redirect ('auth_home')
#         else:
#             return render(request,"user_login.html",{"msg":'Invalid email or password'})

#     else:
#         return render(request,"user_login.html",{"msg":'please submit the form with values'})    






