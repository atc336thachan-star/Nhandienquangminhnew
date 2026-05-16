from django.urls import path
from . import views

app_name = 'services'

urlpatterns = [
    path('', views.danh_sach, name='danh_sach'),
    path('<slug:slug>/', views.chi_tiet, name='chi_tiet'),
]
