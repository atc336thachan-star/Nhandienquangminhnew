from django import forms
from .models import LienHe


class LienHeForm(forms.ModelForm):
    class Meta:
        model = LienHe
        fields = ['ho_ten', 'dien_thoai', 'email', 'dich_vu', 'noi_dung']
        widgets = {
            'ho_ten':     forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nguyễn Văn A'}),
            'dien_thoai': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '0901 234 567'}),
            'email':      forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'email@example.com'}),
            'dich_vu':    forms.Select(attrs={'class': 'form-select'}),
            'noi_dung':   forms.Textarea(attrs={'class': 'form-control', 'rows': 5,
                                                'placeholder': 'Mô tả yêu cầu của bạn...'}),
        }
        labels = {
            'ho_ten':     'Họ tên *',
            'dien_thoai': 'Điện thoại *',
            'email':      'Email',
            'dich_vu':    'Dịch vụ cần tư vấn',
            'noi_dung':   'Nội dung yêu cầu *',
        }
