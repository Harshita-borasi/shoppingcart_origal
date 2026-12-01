from django.db import models

# Create your models here.
class Users(models.Model):
    fname = models.CharField(max_length=30,)
    mname = models.CharField(max_length=30)
    lname = models.CharField(max_length=30)
    email = models.EmailField()
    password = models.CharField(max_length=255)
    dob = models.DateField()
    mobile = models.PositiveBigIntegerField()
    gender = models.CharField(max_length=6)


