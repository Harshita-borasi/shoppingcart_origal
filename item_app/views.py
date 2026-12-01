from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from django.core.files.storage import FileSystemStorage
from django.template import loader
from user.models import Users
from .models import Category,Company,Item,Customer, Country,State,City

# Create your views here.
def site_login(request):
    return render(request,'site_login.html',{'msg':''})
def site_login_submit(request):
    userQuerySetObj = Users.objects.filter(email=request.POST.get('email'), password=request.POST.get('password'))
    userobj = list(userQuerySetObj)
    if  len(userobj)==1:
        request.session['admin_executive_id']=userobj[0].id
        return redirect('addcategory')
    else:
        return render(request,'site_login.html',{'msg':'login credentials mismatched'})


def addcategory (request):
    if request.session.get('admin_executive_id','')!='' and request.session.get('admin_executive_id')>0:
        return render(request,'addcategory.html',{'msg':''})
    else:
        return render(request,'site_login.html',{'msg':'Please login first'})

def addcat_submit(request):
    if request.method == "POST":
        catobj = Category.objects.create(catname=request.POST.get('cat_name'))
        if catobj.id>0:
            return render(request,'addcategory.html',{'msg':'Category Added'})
        else:
            return render(request,'addcategory.html',{'msg':'unable to add category. try again!!'})
    else:
        return redirect('addcategory')  


def addcompany(request):
    return render(request,'addcompany.html',{'msg':''})

def addcompany_submit(request):
    if request.method == "POST":
        companyobj = Company.objects.create(comp_name=request.POST.get('comp_name'),email=request.POST.get('email'),address=request.POST.get('comp_add'),comp_phone=request.POST.get('comp_phone'))
        if companyobj.id>0:
            return render(request,'addcompany.html',{'msg':'Company Added'})
        else:
            return render(request,'addcompany.html',{'msg':'unable to add company. try again!!'})
    else:
        return redirect('addcompany') 

def addcustomer(request):
    return render(request,'addcustomer.html',{'msg':''})

def addcustomer_submit(request):
    if request.method == "POST":
        customerobj = Customer.objects.create(fname=request.POST.get('fname'),lname=request.POST.get('lname'),email=request.POST.get('email'),password=request.POST.get('password'))
        if customerobj.id>0:
            return render(request,'addcustomer.html',{'msg':'Customer Added'})
        else:
            return render(request,'addcustomer.html',{'msg':'unable to add Customer. try again!!'})
    else:
        return redirect('addcustomer')     
 

def additem(request):
    catlist = Category.objects.all()
    complist = Company.objects.all()
    return render(request,'additem.html',{'msg':'','catlist':catlist,'companylist':complist})

def additem_submit(request):
    if request.method == "POST" and request.FILES['item_image']:
        uploadedfile = request.FILES['item_image']
        if uploadedfile.content_type=="image/jpeg" or uploadedfile.content_type=="image/jpg" or uploadedfile.content_type=="image/png" :
            fs = FileSystemStorage()
            doe_var = request.POST.get('doe')
            if doe_var=='':
                doe_var=None

            catobj=Category()
            catobj.id = request.POST.get('catid')
                
            compobj=Company()
            compobj.id = request.POST.get('compid')
            uploaded_filename = fs.save(uploadedfile.name,uploadedfile)
            itemobj=Item.objects.create(itemname=request.POST.get('item_name'),cp=request.POST.get('cp'),sp=request.POST.get('sp'),discount=request.POST.get('discount'),dom=request.POST.get('dom'),doe=doe_var,maxqty=request.POST.get('max_qty'),Category=catobj,Company=compobj,item_image=uploaded_filename)
            catlist = Category.objects.all()
            complist = Company.objects.all()

            if itemobj.id>0:
                return render(request,'additem.html',{'msg':'item added','catlist':catlist,'companylist':complist})
            else:
                return render(request,'additem.html',{'msg':'Unable to add item','catlist':catlist,'companylist':complist})
    else:
        return redirect('additem')

def logout(request):
    del request.session['admin_executive_id']
    return redirect('site_login')
    
def addcountry(request):
    return render(request,'addcountry.html',{'msg':''})

def addcountry_submit(request):
    if request.method == "POST":
        country_obj = Country.objects.create(country_name=request.POST.get('country_name'))
        if country_obj.id>0:
            return render(request,'addcountry.html',{'msg':'Country Added'})
        else:
            return render(request,'addcountry.html',{'msg':'unable to add country. try again!!'})
    else:
        return redirect('addcountry') 

def addstate(request):
    countrylist = Country.objects.all()
    return render(request,'addstate.html',{'msg':'','countrylist':countrylist})

def addstate_submit(request):
    if request.method == "POST":
        statename = request.POST.get('state_name')
        countryobj = Country()
        countryobj.id = request.POST.get('countryid')

        state_object = State.objects.create(statename = statename,country = countryobj)
        countrylist = Country.objects.all()
        if state_object.id>0:
            return render(request,'addstate.html',{'msg':'State Added'})
        else:
            return render(request,'addstate.html',{'msg':'unable to add State. try again!!','countrylist': countrylist})
    else:
        return redirect('addstate') 


def addcity(request):
    statelist = State.objects.all()
    return render(request,'addcity.html',{'msg':'','statelist':statelist})

def addcity_submit(request):
    if request.method == "POST":
        cityname = request.POST.get('city_name')
        stateobj = State()
        stateobj.id = request.POST.get('stateid')

        cityobj = City.objects.create(cityname = cityname,state = stateobj)
        statelist = State.objects.all()
        if cityobj.id>0:
            return render(request,'addcity.html',{'msg':'City Added','statelist':statelist})
        else:
            return render(request,'addcity.html',{'msg':'unable to add city . try again!!','statelist': statelist})
    else:
        return redirect('addcity')   




                    