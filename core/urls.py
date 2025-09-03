# core/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("blog/", views.blog_list, name="blog_list"),
    path("blog/<slug:slug>/", views.blog_detail, name="blog_detail"),
    path("ventures/", views.ventures, name="ventures"),
    path("experience/", views.experience, name="experience"),
    path("contact/", views.contact, name="contact"),
    # custom lightweight admin
    path("admin-amarnath/", views.admin_amarnath_login, name="admin_amarnath"),
    path("admin-amarnath/dashboard/", views.admin_amarnath_dashboard, name="admin_amarnath_dashboard"),
    path("admin-amarnath/logout/", views.admin_amarnath_logout, name="admin_amarnath_logout"),
]
