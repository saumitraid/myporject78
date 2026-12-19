from django.urls import path
from .import views

urlpatterns = [
    path('', views.home, name='home-page'),
    path('about', views.about, name='about-page'),
    path('contact', views.contact, name='cont-page'),
    path('reg', views.userReg, name="reg-page"),
    path('login', views.userLogin, name="login-page"),
    path('logout', views.userLogout, name="logout-page"),
]