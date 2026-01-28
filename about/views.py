from django.shortcuts import render, get_object_or_404
from .models import (
    CompanyInfo, CoreValue, TeamMember, BoardCommittee, Milestone, Award,
    Location, Partner, CorporateResponsibilityArea, CSRInitiative,
    CultureValue, DiversityMetric, EmployeeBenefit, EthicsPolicy,
    NewsArticle, PressResource, CareerBenefit, LearningProgram, ExpertiseArea
)


def get_company_info():
    """Helper to get company info singleton"""
    return CompanyInfo.get_instance()


# Main About Page
def about_home(request):
    context = {
        'company': get_company_info(),
        'core_values': CoreValue.objects.filter(is_active=True)[:4],
        'milestones': Milestone.objects.filter(is_active=True, is_major=True)[:4],
        'awards': Award.objects.filter(is_active=True)[:4],
    }
    return render(request, 'about/about_home.html', context)


# Company Overview
def who_we_are(request):
    context = {
        'company': get_company_info(),
        'core_values': CoreValue.objects.filter(is_active=True),
        'expertise_areas': ExpertiseArea.objects.filter(is_active=True),
    }
    return render(request, 'about/who_we_are.html', context)


def our_story(request):
    context = {
        'company': get_company_info(),
        'milestones': Milestone.objects.filter(is_active=True)[:6],
        'core_values': CoreValue.objects.filter(is_active=True)[:4],
    }
    return render(request, 'about/our_story.html', context)


def history(request):
    context = {
        'company': get_company_info(),
        'milestones': Milestone.objects.filter(is_active=True),
    }
    return render(request, 'about/history.html', context)


# Leadership & Governance
def leadership(request):
    context = {
        'company': get_company_info(),
        'executives': TeamMember.objects.filter(category='executive', is_active=True),
        'regional_leaders': TeamMember.objects.filter(category='regional', is_active=True),
    }
    return render(request, 'about/leadership.html', context)


def board_of_directors(request):
    context = {
        'company': get_company_info(),
        'board_members': TeamMember.objects.filter(category='board', is_active=True),
        'committees': BoardCommittee.objects.filter(is_active=True),
    }
    return render(request, 'about/board_of_directors.html', context)


def governance(request):
    context = {
        'company': get_company_info(),
        'committees': BoardCommittee.objects.filter(is_active=True),
        'ethics_policies': EthicsPolicy.objects.filter(is_active=True)[:3],
    }
    return render(request, 'about/governance.html', context)


# Culture & People
def culture(request):
    context = {
        'company': get_company_info(),
        'culture_values': CultureValue.objects.filter(is_active=True),
        'benefits': EmployeeBenefit.objects.filter(is_active=True)[:6],
    }
    return render(request, 'about/culture.html', context)


def life_at_company(request):
    context = {
        'company': get_company_info(),
        'benefits': EmployeeBenefit.objects.filter(is_active=True),
        'culture_values': CultureValue.objects.filter(is_active=True),
    }
    return render(request, 'about/life_at_company.html', context)


def diversity_inclusion(request):
    context = {
        'company': get_company_info(),
        'metrics': DiversityMetric.objects.filter(is_active=True),
        'initiatives': CSRInitiative.objects.filter(area__slug='diversity', is_active=True),
    }
    return render(request, 'about/diversity_inclusion.html', context)


# Corporate Responsibility
def corporate_responsibility(request):
    context = {
        'company': get_company_info(),
        'csr_areas': CorporateResponsibilityArea.objects.filter(is_active=True),
    }
    return render(request, 'about/corporate_responsibility.html', context)


def sustainability(request):
    try:
        sustainability_area = CorporateResponsibilityArea.objects.get(slug='sustainability')
        initiatives = sustainability_area.initiatives.filter(is_active=True)
    except CorporateResponsibilityArea.DoesNotExist:
        sustainability_area = None
        initiatives = []
    
    context = {
        'company': get_company_info(),
        'area': sustainability_area,
        'initiatives': initiatives,
    }
    return render(request, 'about/sustainability.html', context)


def community_impact(request):
    try:
        community_area = CorporateResponsibilityArea.objects.get(slug='community')
        initiatives = community_area.initiatives.filter(is_active=True)
    except CorporateResponsibilityArea.DoesNotExist:
        community_area = None
        initiatives = []
    
    context = {
        'company': get_company_info(),
        'area': community_area,
        'initiatives': initiatives,
    }
    return render(request, 'about/community_impact.html', context)


# Ethics & Compliance
def ethics_and_compliance(request):
    context = {
        'company': get_company_info(),
        'policies': EthicsPolicy.objects.filter(is_active=True),
    }
    return render(request, 'about/ethics_and_compliance.html', context)


def code_of_conduct(request):
    try:
        policy = EthicsPolicy.objects.get(slug='code-of-conduct')
    except EthicsPolicy.DoesNotExist:
        policy = None
    
    context = {
        'company': get_company_info(),
        'policy': policy,
    }
    return render(request, 'about/code_of_conduct.html', context)


def privacy_compliance(request):
    try:
        policy = EthicsPolicy.objects.get(slug='privacy')
    except EthicsPolicy.DoesNotExist:
        policy = None
    
    context = {
        'company': get_company_info(),
        'policy': policy,
        'policies': EthicsPolicy.objects.filter(is_active=True, slug__icontains='privacy'),
    }
    return render(request, 'about/privacy_compliance.html', context)


# Awards & Recognition
def awards(request):
    context = {
        'company': get_company_info(),
        'awards': Award.objects.filter(is_active=True),
    }
    return render(request, 'about/awards.html', context)


def milestones(request):
    context = {
        'company': get_company_info(),
        'milestones': Milestone.objects.filter(is_active=True),
    }
    return render(request, 'about/milestones.html', context)


# Global Presence
def locations(request):
    context = {
        'company': get_company_info(),
        'headquarters': Location.objects.filter(location_type='headquarters', is_active=True),
        'regional_offices': Location.objects.filter(location_type='regional', is_active=True),
        'delivery_centers': Location.objects.filter(location_type='delivery', is_active=True),
        'all_locations': Location.objects.filter(is_active=True),
    }
    return render(request, 'about/locations.html', context)


def global_delivery_centers(request):
    context = {
        'company': get_company_info(),
        'delivery_centers': Location.objects.filter(location_type='delivery', is_active=True),
    }
    return render(request, 'about/global_delivery_centers.html', context)


# Partnerships & Alliances
def partners(request):
    context = {
        'company': get_company_info(),
        'technology_partners': Partner.objects.filter(partner_type='technology', is_active=True),
        'cloud_partners': Partner.objects.filter(partner_type='cloud', is_active=True),
        'strategic_partners': Partner.objects.filter(partner_type='strategic', is_active=True),
        'all_partners': Partner.objects.filter(is_active=True),
    }
    return render(request, 'about/partners.html', context)


def technology_alliances(request):
    context = {
        'company': get_company_info(),
        'partners': Partner.objects.filter(partner_type='technology', is_active=True),
        'cloud_partners': Partner.objects.filter(partner_type='cloud', is_active=True),
    }
    return render(request, 'about/technology_alliances.html', context)


# Careers-related About info
def careers_overview(request):
    context = {
        'company': get_company_info(),
        'benefits': CareerBenefit.objects.filter(is_active=True),
        'culture_values': CultureValue.objects.filter(is_active=True)[:4],
    }
    return render(request, 'about/careers_overview.html', context)


def talent_development(request):
    context = {
        'company': get_company_info(),
        'programs': LearningProgram.objects.filter(is_active=True),
    }
    return render(request, 'about/talent_development.html', context)


# About-related Newsroom
def about_news(request):
    context = {
        'company': get_company_info(),
        'featured_articles': NewsArticle.objects.filter(is_active=True, is_featured=True)[:3],
        'articles': NewsArticle.objects.filter(is_active=True)[:10],
    }
    return render(request, 'about/about_news.html', context)


def press_resources(request):
    context = {
        'company': get_company_info(),
        'resources': PressResource.objects.filter(is_active=True),
        'logos': PressResource.objects.filter(resource_type='logo', is_active=True),
        'fact_sheets': PressResource.objects.filter(resource_type='fact_sheet', is_active=True),
        'media_kits': PressResource.objects.filter(resource_type='media_kit', is_active=True),
    }
    return render(request, 'about/press_resources.html', context)
