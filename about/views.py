from django.shortcuts import render

# Main About Page
def about_home(request):
    return render(request, 'about/about_home.html')

# Company Overview
def who_we_are(request):
    return render(request, 'about/who_we_are.html')

def our_story(request):
    return render(request, 'about/our_story.html')

def history(request):
    return render(request, 'about/history.html')

# Leadership & Governance
def leadership(request):
    return render(request, 'about/leadership.html')

def board_of_directors(request):
    return render(request, 'about/board_of_directors.html')

def governance(request):
    return render(request, 'about/governance.html')

# Culture & People
def culture(request):
    return render(request, 'about/culture.html')

def life_at_company(request):
    return render(request, 'about/life_at_company.html')

def diversity_inclusion(request):
    return render(request, 'about/diversity_inclusion.html')

# Corporate Responsibility
def corporate_responsibility(request):
    return render(request, 'about/corporate_responsibility.html')

def sustainability(request):
    return render(request, 'about/sustainability.html')

def community_impact(request):
    return render(request, 'about/community_impact.html')

# Ethics & Compliance
def ethics_and_compliance(request):
    return render(request, 'about/ethics_and_compliance.html')

def code_of_conduct(request):
    return render(request, 'about/code_of_conduct.html')

def privacy_compliance(request):
    return render(request, 'about/privacy_compliance.html')

# Awards & Recognition
def awards(request):
    return render(request, 'about/awards.html')

def milestones(request):
    return render(request, 'about/milestones.html')

# Global Presence
def locations(request):
    return render(request, 'about/locations.html')

def global_delivery_centers(request):
    return render(request, 'about/global_delivery_centers.html')

# Partnerships & Alliances
def partners(request):
    return render(request, 'about/partners.html')

def technology_alliances(request):
    return render(request, 'about/technology_alliances.html')

# Careers-related About info
def careers_overview(request):
    return render(request, 'about/careers_overview.html')

def talent_development(request):
    return render(request, 'about/talent_development.html')

# About-related Newsroom
def about_news(request):
    return render(request, 'about/about_news.html')

def press_resources(request):
    return render(request, 'about/press_resources.html')
