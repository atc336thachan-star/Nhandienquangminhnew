from django.urls import path
from . import views

app_name = 'contact'

urlpatterns = [
    path('', views.lien_he, name='lien_he'),
]
