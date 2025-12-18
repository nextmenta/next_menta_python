from django.shortcuts import render

def index(request):
    """Home page view"""
    context = {
        'page_title': 'NextMenta | Home',
    }
    return render(request, 'home/index.html', context)

def contact(request):
    """Contact page view"""
    context = {
        'page_title': 'Contact Us - NextMenta',
    }
    return render(request, 'home/contact.html', context)

def privacy_policy(request):
    """Privacy Policy page view"""
    context = {
        'page_title': 'Privacy Policy - NextMenta',
    }
    return render(request, 'home/privacy_policy.html', context)

def terms_of_service(request):
    """Terms of Service page view"""
    context = {
        'page_title': 'Terms of Service - NextMenta',
    }
    return render(request, 'home/terms_of_service.html', context)

def cookie_policy(request):
    """Cookie Policy page view"""
    context = {
        'page_title': 'Cookie Policy - NextMenta',
    }
    return render(request, 'home/cookie_policy.html', context)

def accessibility(request):
    """Accessibility page view"""
    context = {
        'page_title': 'Accessibility - NextMenta',
    }
    return render(request, 'home/accessibility.html', context)

def sitemap(request):
    """Sitemap page view"""
    context = {
        'page_title': 'Sitemap - NextMenta',
    }
    return render(request, 'home/sitemap.html', context)