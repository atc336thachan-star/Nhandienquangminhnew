from django.contrib import admin
from .models import LienHe


@admin.register(LienHe)
class LienHeAdmin(admin.ModelAdmin):
    list_display   = ('ho_ten', 'dien_thoai', 'email', 'dich_vu', 'thoi_gian', 'da_xu_ly')
    list_filter    = ('da_xu_ly', 'dich_vu')
    search_fields  = ('ho_ten', 'dien_thoai', 'email', 'noi_dung')
    list_editable  = ('da_xu_ly',)
    readonly_fields = ('ho_ten', 'dien_thoai', 'email', 'dich_vu', 'noi_dung', 'thoi_gian')
    fieldsets = (
        ('Thông tin khách hàng', {
            'fields': ('ho_ten', 'dien_thoai', 'email', 'dich_vu', 'noi_dung', 'thoi_gian')
        }),
        ('Xử lý nội bộ', {
            'fields': ('da_xu_ly', 'ghi_chu')
        }),
    )

    def has_add_permission(self, request):
        return False
