from django.db import models


class LienHe(models.Model):
    """Form liên hệ — lưu vào SQLite3, xem trong Admin"""
    DICH_VU_CHOICES = [
        ('giam-dinh',   'Giám định SHTT'),
        ('dai-dien',    'Đại diện SHTT'),
        ('nhan-hieu',   'Đăng ký nhãn hiệu'),
        ('sang-che',    'Đăng ký sáng chế'),
        ('ban-quyen',   'Đăng ký bản quyền'),
        ('moi-gioi',    'Môi giới công nghệ'),
        ('tu-van',      'Tư vấn pháp lý'),
        ('khac',        'Khác'),
    ]

    ho_ten          = models.CharField('Họ tên', max_length=150)
    dien_thoai      = models.CharField('Điện thoại', max_length=20)
    email           = models.EmailField('Email', blank=True)
    dich_vu         = models.CharField('Dịch vụ cần tư vấn', max_length=50,
                                       choices=DICH_VU_CHOICES, default='khac')
    noi_dung        = models.TextField('Nội dung')
    thoi_gian       = models.DateTimeField('Thời gian gửi', auto_now_add=True)
    da_xu_ly        = models.BooleanField('Đã xử lý', default=False)
    ghi_chu         = models.TextField('Ghi chú nội bộ', blank=True)

    class Meta:
        verbose_name = 'Liên hệ'
        verbose_name_plural = 'Liên hệ từ khách hàng'
        ordering = ['-thoi_gian']

    def __str__(self):
        return f'{self.ho_ten} — {self.dien_thoai} ({self.thoi_gian.strftime("%d/%m/%Y %H:%M")})'
