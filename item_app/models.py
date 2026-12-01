from django.db import models

# Create your models here.
class Company(models.Model):
    comp_name = models.CharField(max_length=30)
    email = models.CharField(max_length=30)
    address = models.CharField(max_length=30)
    comp_phone = models.PositiveBigIntegerField()

    class Meta:
        db_table="company" 

class Customer(models.Model):
    fname = models.CharField(max_length=30)
    lname = models.CharField(max_length=30)
    email = models.CharField(max_length=30)
    password = models.CharField(max_length=30)

    class Meta:
        db_table="customer"         

class Category(models.Model):
    catname = models.CharField(max_length=30)

    class Meta:
            db_table="category" 

class Item(models.Model):
    itemname = models.CharField(max_length=100)
    cp = models.PositiveBigIntegerField()
    sp = models.PositiveBigIntegerField()
    discount = models.PositiveBigIntegerField()
    dom = models.DateField()
    doe = models.DateField(null=True, blank=True)
    maxqty = models.PositiveBigIntegerField()
    Category =models.ForeignKey(Category,on_delete=models.CASCADE,related_name="items")
    Company = models.ForeignKey(Company, on_delete=models.CASCADE)
    item_image = models.CharField(max_length=200,default="")

    class Meta:
         db_table="item"

class Country(models.Model):
    country_name = models.CharField(max_length=30)

    class Meta:
            db_table="country" 

class State(models.Model):
    statename = models.CharField(max_length=30)
    country = models.ForeignKey(Country,on_delete=models.CASCADE,related_name="country")
    
    class Meta:
        db_table="state" 

class City(models.Model):
    cityname = models.CharField(max_length=30)
    state = models.ForeignKey(State,on_delete=models.CASCADE,related_name="state")
    
    class Meta:
        db_table="city" 



