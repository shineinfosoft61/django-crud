from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext as _

from .managers import CustomUserManager

class CustomUser(AbstractUser):
    email = models.EmailField(_('email address'), unique=True)
    username = models.CharField(max_length = 125, unique = False, null = True,blank = True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ('username',)

    objects = CustomUserManager()

    def __str__(self):
        return self.email

class Products(models.Model):
    name = models.CharField(max_length=60) 
    price = models.IntegerField(default=0) 
    description = models.CharField( max_length=250, default='', blank=True, null=True) 
    image = models.ImageField(upload_to='media/products/') 