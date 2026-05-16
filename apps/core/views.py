from django.shortcuts import render
from .models import DoiNgu, DoiTac
from apps.news.models import BaiViet
from apps.services.models import DichVu


def trang_chu(request):
    tin_tuc  = BaiViet.objects.filter(hien_thi=True).order_by('-ngay_dang')[:4]
    dich_vu  = DichVu.objects.filter(hien_thi=True).order_by('thu_tu')[:6]
    doi_tac  = DoiTac.objects.all()
    return render(request, 'core/trang_chu.html', {
        'tin_tuc': tin_tuc,
        'dich_vu': dich_vu,
        'doi_tac': doi_tac,
        'page': 'home',
    })


def gioi_thieu(request):
    doi_ngu = DoiNgu.objects.filter(hien_thi=True)
    return render(request, 'core/gioi_thieu.html', {
        'doi_ngu': doi_ngu,
        'page': 'company',
    })

def tra_cuu(request):
    query = request.GET.get('q', '')
    ket_qua_tin_tuc = []
    ket_qua_dich_vu = []
    
    if query:
        ket_qua_tin_tuc = BaiViet.objects.filter(tieu_de__icontains=query, hien_thi=True)
        ket_qua_dich_vu = DichVu.objects.filter(ten__icontains=query, hien_thi=True)
        
    return render(request, 'core/tra_cuu.html', {
        'query': query,
        'ket_qua_tin_tuc': ket_qua_tin_tuc,
        'ket_qua_dich_vu': ket_qua_dich_vu,
        'page': 'search',
    })
