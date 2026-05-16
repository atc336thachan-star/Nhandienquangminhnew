from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.danh_sach, name='danh_sach'),
    path('danh-muc/<slug:slug>/', views.danh_muc, name='danh_muc'),
    path('<slug:slug>/', views.chi_tiet, name='chi_tiet'),
]
