from .models import SiteConfig


def site_context(request):
    """Inject thông tin site vào mọi template"""
    return {'site': SiteConfig.get()}
