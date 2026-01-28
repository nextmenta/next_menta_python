from django.shortcuts import render, get_object_or_404
from .models import Industry

def industries_home(request):
    """List of all industries"""
    industries = Industry.objects.filter(is_active=True).order_by('category', 'name')
    return render(request, 'industries/industries_home.html', {'industries': industries})

def industry_detail(request, slug):
    """Dynamic industry detail view"""
    industry = get_object_or_404(Industry, slug=slug, is_active=True)
    offerings = industry.offerings.all()
    
    # Context for the template
    context = {
        'industry': industry,
        'offerings': offerings,
        'page_title': f"{industry.name} - NextMenta",
    }
    return render(request, 'industries/industry_detail.html', context)
