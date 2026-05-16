from django.shortcuts import render, get_object_or_404
from django.core.paginator import Paginator
from .models import BaiViet, DanhMuc


def danh_sach(request):
    danh_muc_slug = request.GET.get('danh-muc')
    bai_viet = BaiViet.objects.filter(hien_thi=True)
    danh_muc_hien_tai = None

    if danh_muc_slug:
        danh_muc_hien_tai = get_object_or_404(DanhMuc, slug=danh_muc_slug)
        bai_viet = bai_viet.filter(danh_muc=danh_muc_hien_tai)

    paginator = Paginator(bai_viet, 9)
    page_obj  = paginator.get_page(request.GET.get('page'))

    return render(request, 'news/danh_sach.html', {
        'page_obj': page_obj,
        'danh_muc_list': DanhMuc.objects.all(),
        'danh_muc_hien_tai': danh_muc_hien_tai,
        'page': 'news',
    })


def chi_tiet(request, slug):
    bai = get_object_or_404(BaiViet, slug=slug, hien_thi=True)
    bai.luot_xem += 1
    bai.save(update_fields=['luot_xem'])
    lien_quan = BaiViet.objects.filter(
        hien_thi=True, danh_muc=bai.danh_muc
    ).exclude(pk=bai.pk)[:4]
    return render(request, 'news/chi_tiet.html', {
        'bai': bai,
        'lien_quan': lien_quan,
        'page': 'news',
    })


def danh_muc(request, slug):
    dm = get_object_or_404(DanhMuc, slug=slug)
    bai_viet = BaiViet.objects.filter(hien_thi=True, danh_muc=dm)
    paginator = Paginator(bai_viet, 9)
    page_obj  = paginator.get_page(request.GET.get('page'))
    return render(request, 'news/danh_sach.html', {
        'page_obj': page_obj,
        'danh_muc_list': DanhMuc.objects.all(),
        'danh_muc_hien_tai': dm,
        'page': 'news',
    })
