
from django.urls import path, include
from django.conf import settings
from . import views
from django.conf.urls.static import static
from myapp import views as user_view
from django.contrib.auth import views as auth
 
urlpatterns = [
    path('', views.index, name ='index'),
    path('login', views.Login, name ='login'),
    path('otp', views.otp, name ='otp'),
    path('register', views.register, name ='register'),
    path('logout/', views.logout_view, name ='logout'),
    path('product/', views.product_view, name ='product'),




]