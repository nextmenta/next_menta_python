from django.shortcuts import render

def index(request):
    """Home page view"""
    context = {
        'page_title': 'NextMenta | Home',
    }
    return render(request, 'home/index.html', context)

from .forms import ContactForm, NewsletterForm
from django.contrib import messages
from django.shortcuts import redirect
from django.http import JsonResponse
from django.views.decorators.http import require_POST

def contact(request):
    """Contact page view"""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Your message has been sent successfully! We will get back to you soon.')
            return redirect('home:contact')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ContactForm()

    context = {
        'page_title': 'Contact Us - NextMenta',
        'form': form,
    }
    return render(request, 'home/contact.html', context)

@require_POST
def subscribe(request):
    """Handle newsletter subscription via AJAX"""
    form = NewsletterForm(request.POST)
    if form.is_valid():
        try:
            form.save()
            return JsonResponse({'status': 'success', 'message': 'Thank you for subscribing!'})
        except Exception:
             # Handle duplicate email or other db errors if generic
             # But form.is_valid checks uniqueness if unique=True on model? 
             # Yes unique=True on model creates a form validation error usually.
             pass
    
    # If invalid, check if email already exists
    if form.errors.get('email') and 'already exists' in str(form.errors['email']):
         return JsonResponse({'status': 'success', 'message': 'You are already subscribed!'})
         
    return JsonResponse({'status': 'error', 'message': 'Invalid email address.'}, status=400)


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