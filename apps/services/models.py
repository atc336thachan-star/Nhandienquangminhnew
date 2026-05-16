from django.db import models
from django.urls import reverse


class DichVu(models.Model):
    ICON_CHOICES = [
        ('fa-search', 'Giám định'),
        ('fa-file-contract', 'Đại diện'),
        ('fa-lightbulb', 'Môi giới'),
        ('fa-flask', 'Công nghệ'),
        ('fa-gavel', 'Pháp lý'),
        ('fa-globe-asia', 'Quốc tế'),
        ('fa-registered', 'Đăng ký'),
        ('fa-copyright', 'Bản quyền'),
        ('fa-handshake', 'Chuyển giao'),
        ('fa-microchip', 'Vi mạch'),
    ]

    ten         = models.CharField('Tên dịch vụ', max_length=200)
    slug        = models.SlugField('Slug', unique=True, blank=True)
    icon        = models.CharField('Icon (Font Awesome)', max_length=50,
                                   choices=ICON_CHOICES, default='fa-search')
    mo_ta_ngan  = models.CharField('Mô tả ngắn', max_length=300)
    noi_dung    = models.TextField('Nội dung chi tiết', blank=True)
    thu_tu      = models.PositiveIntegerField('Thứ tự', default=0)
    hien_thi    = models.BooleanField('Hiển thị', default=True)
    noi_bat     = models.BooleanField('Nổi bật trang chủ', default=False)

    class Meta:
        verbose_name = 'Dịch vụ'
        verbose_name_plural = 'Dịch vụ'
        ordering = ['thu_tu', 'ten']

    def __str__(self):
        return self.ten

    def save(self, *args, **kwargs):
        from django.utils.text import slugify
        if not self.slug:
            self.slug = slugify(self.ten)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('services:chi_tiet', args=[self.slug])


class BieuMau(models.Model):
    """Biểu mẫu tải xuống"""
    ten         = models.CharField('Tên biểu mẫu', max_length=200)
    mo_ta       = models.CharField('Mô tả', max_length=300, blank=True)
    file        = models.FileField('File', upload_to='bieu-mau/')
    thu_tu      = models.PositiveIntegerField('Thứ tự', default=0)
    hien_thi    = models.BooleanField('Hiển thị', default=True)

    class Meta:
        verbose_name = 'Biểu mẫu'
        verbose_name_plural = 'Biểu mẫu tải xuống'
        ordering = ['thu_tu', 'ten']

    def __str__(self):
        return self.ten
