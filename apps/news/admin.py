from django.contrib import admin
from .models import DanhMuc, BaiViet


@admin.register(DanhMuc)
class DanhMucAdmin(admin.ModelAdmin):
    list_display  = ('ten', 'slug', 'thu_tu')
    list_editable = ('thu_tu',)
    prepopulated_fields = {'slug': ('ten',)}


@admin.register(BaiViet)
class BaiVietAdmin(admin.ModelAdmin):
    list_display   = ('tieu_de', 'danh_muc', 'ngay_dang', 'hien_thi', 'noi_bat', 'luot_xem')
    list_filter    = ('hien_thi', 'noi_bat', 'danh_muc')
    search_fields  = ('tieu_de', 'tom_tat', 'noi_dung')
    list_editable  = ('hien_thi', 'noi_bat')
    readonly_fields = ('luot_xem', 'ngay_cap_nhat')
    prepopulated_fields = {'slug': ('tieu_de',)}
    fieldsets = (
        ('Nội dung', {
            'fields': ('tieu_de', 'slug', 'danh_muc', 'anh_dai_dien', 'tom_tat', 'noi_dung')
        }),
        ('Cài đặt', {
            'fields': ('hien_thi', 'noi_bat', 'luot_xem', 'ngay_cap_nhat')
        }),
    )
