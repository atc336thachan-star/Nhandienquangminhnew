from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import LienHeForm


def lien_he(request):
    if request.method == 'POST':
        form = LienHeForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Cảm ơn bạn đã liên hệ! Chúng tôi sẽ phản hồi trong thời gian sớm nhất.')
            return redirect('contact:lien_he')
    else:
        form = LienHeForm()

    return render(request, 'contact/lien_he.html', {
        'form': form,
        'page': 'contact',
    })
