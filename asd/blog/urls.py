from django.urls import path
from . import views

urlpatterns = [
    path("", views.hello, name="blog_hello"),
    path("eco/<str:text>", views.eco, name="blog_eco"),
    path("info", views.info, name="blog_info"),
    path("home", views.home, name="blog_home"),
    path("contato/<str:phone>", views.contato, name="blog_contato"),
    path("about", views.about, name="blog_about")
]