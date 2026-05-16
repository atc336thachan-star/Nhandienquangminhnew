from django.contrib import admin
from .models import SiteConfig, DoiNgu, DoiTac


@admin.register(SiteConfig)
class SiteConfigAdmin(admin.ModelAdmin):
    fieldsets = (
        ('Thông tin công ty', {
            'fields': ('ten_cong_ty', 'slogan', 'logo')
        }),
        ('Liên hệ', {
            'fields': ('dien_thoai', 'email', 'website', 'facebook', 'zalo')
        }),
        ('Địa chỉ', {
            'fields': ('dia_chi_tru_so', 'dia_chi_vpgd', 'google_maps_url')
        }),
    )

    def has_add_permission(self, request):
        return not SiteConfig.objects.exists()

    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(DoiNgu)
class DoiNguAdmin(admin.ModelAdmin):
    list_display  = ('ho_ten', 'chuc_danh', 'thu_tu', 'hien_thi')
    list_editable = ('thu_tu', 'hien_thi')
    search_fields = ('ho_ten', 'chuc_danh')
    list_filter   = ('hien_thi',)


@admin.register(DoiTac)
class DoiTacAdmin(admin.ModelAdmin):
    list_display  = ('ten', 'website', 'thu_tu')
    list_editable = ('thu_tu',)
    search_fields = ('ten',)
