from django.shortcuts import render, get_object_or_404
from .models import (
    ServiceCategory, Service, ServicesPageSettings, WhyChoosePoint,
    ClientLogo, Award, ServiceResource
)


# ============================================
# MAIN SERVICES PAGE
# ============================================
def services_home(request):
    """Main services landing page with all categories"""
    settings = ServicesPageSettings.get_instance()
    categories = ServiceCategory.objects.filter(is_active=True).prefetch_related(
        'services'
    )
    why_choose_points = WhyChoosePoint.objects.filter(is_active=True)
    featured_services = Service.objects.filter(is_active=True, is_featured=True)[:6]
    client_logos = ClientLogo.objects.filter(is_active=True) if settings.show_client_logos else []
    awards = Award.objects.filter(is_active=True) if settings.show_awards else []
    
    context = {
        'page_title': 'Services - NextMenta',
        'settings': settings,
        'categories': categories,
        'why_choose_points': why_choose_points,
        'featured_services': featured_services,
        'client_logos': client_logos,
        'awards': awards,
        'total_services': Service.objects.filter(is_active=True).count(),
        'total_categories': categories.count(),
    }
    return render(request, 'services/services_home.html', context)


# ============================================
# SERVICE CATEGORY PAGES
# ============================================
def category_detail(request, category_slug):
    """Service category detail page showing all services in the category"""
    category = get_object_or_404(ServiceCategory, slug=category_slug, is_active=True)
    services = category.services.filter(is_active=True)
    
    # Get other categories for sidebar/navigation
    other_categories = ServiceCategory.objects.filter(is_active=True).exclude(id=category.id)
    
    context = {
        'page_title': f'{category.name} - NextMenta Services',
        'category': category,
        'services': services,
        'other_categories': other_categories,
    }
    return render(request, 'services/category_detail.html', context)


# ============================================
# INDIVIDUAL SERVICE PAGES
# ============================================
def service_detail(request, service_slug):
    """Individual service detail page"""
    service = get_object_or_404(
        Service.objects.select_related('category').prefetch_related(
            'process_steps', 'deliverables', 'faqs', 'testimonials', 'case_studies',
            'packages', 'resources'
        ),
        slug=service_slug,
        is_active=True
    )
    
    # Related services from same category
    related_services = Service.objects.filter(
        category=service.category,
        is_active=True
    ).exclude(id=service.id)[:3]
    
    # Get other categories for navigation
    categories = ServiceCategory.objects.filter(is_active=True)
    
    # Client logos and awards for trust indicators
    client_logos = ClientLogo.objects.filter(is_active=True)[:8]
    awards = Award.objects.filter(is_active=True)[:4]
    
    # Get resources for this service
    resources = service.resources.filter(is_active=True)[:3] if service.show_resources else []
    
    # Get packages for this service
    packages = service.packages.filter(is_active=True) if service.show_packages else []
    
    context = {
        'page_title': f'{service.meta_title or service.name} - NextMenta',
        'meta_description': service.meta_description or service.short_description,
        'service': service,
        'category': service.category,
        'related_services': related_services,
        'categories': categories,
        'process_steps': service.process_steps.all(),
        'deliverables': service.deliverables.all(),
        'faqs': service.faqs.filter(is_active=True),
        'testimonials': service.testimonials.filter(is_featured=True)[:3],
        'case_studies': service.case_studies.filter(is_featured=True)[:2],
        'client_logos': client_logos,
        'awards': awards,
        'resources': resources,
        'packages': packages,
    }
    return render(request, 'services/service_detail.html', context)


# ============================================
# LEGACY URL REDIRECTS / COMPATIBILITY
# ============================================
# These views maintain backward compatibility with old static URLs
# They now redirect to or render the dynamic service pages

def strategy_consulting(request):
    return service_detail(request, 'strategy-consulting')

def digital_transformation(request):
    return service_detail(request, 'digital-transformation')

def business_consulting(request):
    return service_detail(request, 'business-consulting')

def enterprise_architecture(request):
    return service_detail(request, 'enterprise-architecture')

def engineering(request):
    return service_detail(request, 'engineering')

def software_development(request):
    return service_detail(request, 'software-development')

def platform_engineering(request):
    return service_detail(request, 'platform-engineering')

def qa_testing(request):
    return service_detail(request, 'qa-testing')

def devops_engineering(request):
    return service_detail(request, 'devops-engineering')

def cloud_services(request):
    return service_detail(request, 'cloud-services')

def cloud_migration(request):
    return service_detail(request, 'cloud-migration')

def cloud_native(request):
    return service_detail(request, 'cloud-native')

def cloud_security(request):
    return service_detail(request, 'cloud-security')

def ai_data(request):
    return service_detail(request, 'ai-data')

def machine_learning(request):
    return service_detail(request, 'machine-learning')

def data_engineering(request):
    return service_detail(request, 'data-engineering')

def analytics(request):
    return service_detail(request, 'analytics')

def automation_rpa(request):
    return service_detail(request, 'automation-rpa')

def cyber_security(request):
    return service_detail(request, 'cyber-security')

def risk_management(request):
    return service_detail(request, 'risk-management')

def threat_detection(request):
    return service_detail(request, 'threat-detection')

def identity_access(request):
    return service_detail(request, 'identity-access')

def customer_experience(request):
    return service_detail(request, 'customer-experience')

def ux_design(request):
    return service_detail(request, 'ux-design')

def product_design(request):
    return service_detail(request, 'product-design')

def branding(request):
    return service_detail(request, 'branding')

def managed_services(request):
    return service_detail(request, 'managed-services')

def it_support(request):
    return service_detail(request, 'it-support')

def infrastructure_management(request):
    return service_detail(request, 'infrastructure-management')

def application_support(request):
    return service_detail(request, 'application-support')

def emerging_tech(request):
    return service_detail(request, 'emerging-tech')

def blockchain(request):
    return service_detail(request, 'blockchain')

def iot(request):
    return service_detail(request, 'iot')

def metaverse(request):
    return service_detail(request, 'metaverse')

def robotics(request):
    return service_detail(request, 'robotics')
