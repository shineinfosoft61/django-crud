from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser,Products


class UserRegisterForm(UserCreationForm):
 
	class Meta:
		model = CustomUser
		fields = ['email','first_name','password1', 'password2',]



 
class OtpForm(forms.Form):
    otp = forms.IntegerField(help_text = "Enter 6 digit otp number")

class ProductForm(forms.ModelForm):  
    class Meta:  
        model = Products  
        fields = "__all__"  