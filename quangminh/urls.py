from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('tin-tuc/', include('apps.news.urls')),
    path('dich-vu/', include('apps.services.urls')),
    path('lien-he/', include('apps.contact.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

# Tuỳ chỉnh admin site
admin.site.site_header = 'Quang Minh SHTT — Quản Trị'
admin.site.site_title = 'Quang Minh Admin'
admin.site.index_title = 'Bảng Điều Khiển'
