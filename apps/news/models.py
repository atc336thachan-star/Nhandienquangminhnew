from django.db import models
from django.utils.text import slugify
from django.urls import reverse
import unicodedata, re


def vi_slugify(text):
    """Slug hóa tiếng Việt"""
    vi_map = str.maketrans(
        'àáảãạăắằẳẵặâấầẩẫậèéẻẽẹêếềểễệìíỉĩịòóỏõọôốồổỗộơớờởỡợùúủũụưứừửữựỳýỷỹỵđ'
        'ÀÁẢÃẠĂẮẰẲẴẶÂẤẦẨẪẬÈÉẺẼẸÊẾỀỂỄỆÌÍỈĨỊÒÓỎÕỌÔỐỒỔỖỘƠỚỜỞỠỢÙÚỦŨỤƯỨỪỬỮỰỲÝỶỸỴĐ',
        'aaaaaaaaaaaaaaaaaeeeeeeeeeeeiiiiiooooooooooooooooouuuuuuuuuuuyyyyyd'
        'AAAAAAAAAAAAAAAAAEEEEEEEEEEEIIIIIOOOOOOOOOOOOOOOOOUUUUUUUUUUUYYYYYD'
    )
    text = text.translate(vi_map)
    return slugify(text)


class DanhMuc(models.Model):
    ten     = models.CharField('Tên danh mục', max_length=100)
    slug    = models.SlugField('Slug', unique=True, blank=True)
    thu_tu  = models.PositiveIntegerField('Thứ tự', default=0)

    class Meta:
        verbose_name = 'Danh mục'
        verbose_name_plural = 'Danh mục tin tức'
        ordering = ['thu_tu', 'ten']

    def __str__(self):
        return self.ten

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = vi_slugify(self.ten)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('news:danh_muc', args=[self.slug])


class BaiViet(models.Model):
    tieu_de     = models.CharField('Tiêu đề', max_length=300)
    slug        = models.SlugField('Slug', unique=True, blank=True, max_length=350)
    danh_muc    = models.ForeignKey(DanhMuc, on_delete=models.SET_NULL,
                                    null=True, blank=True,
                                    verbose_name='Danh mục',
                                    related_name='bai_viet')
    anh_dai_dien = models.ImageField('Ảnh đại diện', upload_to='tin-tuc/', blank=True, null=True)
    tom_tat     = models.TextField('Tóm tắt', max_length=500, blank=True)
    noi_dung    = models.TextField('Nội dung')
    ngay_dang   = models.DateField('Ngày đăng', auto_now_add=True)
    ngay_cap_nhat = models.DateTimeField('Cập nhật', auto_now=True)
    hien_thi    = models.BooleanField('Hiển thị', default=True)
    noi_bat     = models.BooleanField('Nổi bật', default=False)
    luot_xem    = models.PositiveIntegerField('Lượt xem', default=0)

    class Meta:
        verbose_name = 'Bài viết'
        verbose_name_plural = 'Tin tức & Bài viết'
        ordering = ['-ngay_dang']

    def __str__(self):
        return self.tieu_de

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = vi_slugify(self.tieu_de)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('news:chi_tiet', args=[self.slug])
