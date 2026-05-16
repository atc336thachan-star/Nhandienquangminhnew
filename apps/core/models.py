from django.db import models


class SiteConfig(models.Model):
    """Cấu hình thông tin chung của website — quản lý qua Admin"""
    ten_cong_ty     = models.CharField('Tên công ty', max_length=200,
                                       default='Công ty TNHH Giám Định SHTT Quang Minh')
    slogan          = models.CharField('Slogan', max_length=300,
                                       default='Uy tín — Chuyên nghiệp — Chính xác')
    dien_thoai      = models.CharField('Điện thoại', max_length=50, default='+84 904 229 218')
    email           = models.EmailField('Email', default='info@quangminh.com.vn')
    dia_chi_tru_so  = models.TextField('Địa chỉ trụ sở',
                                       default='A1 lô 18 KĐT Định Công, P. Phương Liệt, Hà Nội')
    dia_chi_vpgd    = models.TextField('Địa chỉ VP giao dịch', blank=True)
    website         = models.URLField('Website', default='https://www.quangminh.com.vn')
    facebook        = models.URLField('Facebook', blank=True)
    zalo            = models.CharField('Zalo', max_length=20, blank=True)
    google_maps_url = models.URLField('Google Maps embed URL', blank=True)
    logo            = models.ImageField('Logo', upload_to='site/', blank=True, null=True)

    class Meta:
        verbose_name = 'Cấu hình website'
        verbose_name_plural = 'Cấu hình website'

    def __str__(self):
        return self.ten_cong_ty

    @classmethod
    def get(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class DoiNgu(models.Model):
    """Thành viên đội ngũ"""
    ho_ten      = models.CharField('Họ tên', max_length=100)
    chuc_danh   = models.CharField('Chức danh', max_length=150)
    mo_ta       = models.TextField('Mô tả', blank=True)
    anh         = models.ImageField('Ảnh', upload_to='doi-ngu/', blank=True, null=True)
    thu_tu      = models.PositiveIntegerField('Thứ tự', default=0)
    hien_thi    = models.BooleanField('Hiển thị', default=True)

    class Meta:
        verbose_name = 'Thành viên'
        verbose_name_plural = 'Đội ngũ'
        ordering = ['thu_tu', 'ho_ten']

    def __str__(self):
        return f'{self.ho_ten} — {self.chuc_danh}'


class DoiTac(models.Model):
    """Đối tác / đơn vị phối hợp"""
    ten     = models.CharField('Tên đối tác', max_length=200)
    logo    = models.ImageField('Logo', upload_to='doi-tac/', blank=True, null=True)
    website = models.URLField('Website', blank=True)
    thu_tu  = models.PositiveIntegerField('Thứ tự', default=0)

    class Meta:
        verbose_name = 'Đối tác'
        verbose_name_plural = 'Đối tác'
        ordering = ['thu_tu', 'ten']

    def __str__(self):
        return self.ten
