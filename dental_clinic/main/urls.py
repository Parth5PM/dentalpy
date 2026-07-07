from django.urls import path
from . import views


urlpatterns = [

    path('about', views.About),
    path('', views.Home, name="home"),
    path('header', views.Header),
    path('footer', views.Footer),
    path('main', views.Main),
    path('appointment/', views.appointment, name="appointment"),
    path('appointment/success/', views.success, name="success"),

]