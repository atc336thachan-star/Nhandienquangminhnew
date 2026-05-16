from django.shortcuts import render, get_object_or_404
from .models import DichVu, BieuMau


def danh_sach(request):
    dich_vu  = DichVu.objects.filter(hien_thi=True)
    bieu_mau = BieuMau.objects.filter(hien_thi=True)
    return render(request, 'services/danh_sach.html', {
        'dich_vu': dich_vu, 'bieu_mau': bieu_mau, 'page': 'services',
    })


def chi_tiet(request, slug):
    dv = get_object_or_404(DichVu, slug=slug, hien_thi=True)
    return render(request, 'services/chi_tiet.html', {
        'dv': dv,
        'dich_vu_list': DichVu.objects.filter(hien_thi=True),
        'page': 'services',
    })
