from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="home"),
    path("contact/", views.contact, name="contact"),
    path("contact-submit/", views.contact_submit, name="contact_submit"),
]