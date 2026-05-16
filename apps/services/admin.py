from django.contrib import admin
from .models import DichVu, BieuMau


@admin.register(DichVu)
class DichVuAdmin(admin.ModelAdmin):
    list_display   = ('ten', 'icon', 'thu_tu', 'hien_thi', 'noi_bat')
    list_editable  = ('thu_tu', 'hien_thi', 'noi_bat')
    search_fields  = ('ten', 'mo_ta_ngan')
    list_filter    = ('hien_thi', 'noi_bat')
    prepopulated_fields = {'slug': ('ten',)}


@admin.register(BieuMau)
class BieuMauAdmin(admin.ModelAdmin):
    list_display  = ('ten', 'mo_ta', 'thu_tu', 'hien_thi')
    list_editable = ('thu_tu', 'hien_thi')
