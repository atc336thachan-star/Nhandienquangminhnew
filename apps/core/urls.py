from django.urls import path
from . import views

urlpatterns = [
    path('', views.trang_chu, name='trang_chu'),
    path('gioi-thieu/', views.gioi_thieu, name='gioi_thieu'),
    path('tra-cuu/', views.tra_cuu, name='tra_cuu'),
]
