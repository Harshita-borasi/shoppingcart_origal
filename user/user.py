from django import forms

class UserForm (forms.Form):
    fname = forms.CharField(max_length=30,label="Enter first Name")
    mname = forms.CharField(label="enter middle name")
    lname = forms.CharField(max_length=30,label="enter first name")
    email = forms.EmailField(label="enter your email id")
    password = forms.CharField(widget=forms.PasswordInput(),label="Password")
    dob = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}),label="date of birth")
    mobile = forms.CharField(max_length=10, label="mobile")
    gender = forms.ChoiceField(choices=[('','select gender'),('male','Male'),('female','Female')], label= "Gender")