from django.shortcuts import render

# Main
def insights_home(request):
    return render(request, 'insights/insights_home.html')

# Content
def articles(request):
    return render(request, 'insights/articles.html')

def article_detail(request):
    return render(request, 'insights/article_detail.html')

def case_studies(request):
    return render(request, 'insights/case_studies.html')

def case_study_detail(request):
    return render(request, 'insights/case_study_detail.html')

# Resources
def reports(request):
    return render(request, 'insights/reports.html')

def whitepapers(request):
    return render(request, 'insights/whitepapers.html')

def ebooks(request):
    return render(request, 'insights/ebooks.html')

# Knowledge Base
def blogs(request):
    return render(request, 'insights/blogs.html')

def innovation(request):
    return render(request, 'insights/innovation.html')

def research(request):
    return render(request, 'insights/research.html')

# Media
def podcasts(request):
    return render(request, 'insights/podcasts.html')

def videos(request):
    return render(request, 'insights/videos.html')

# Technology Insights
def tech_trends(request):
    return render(request, 'insights/tech_trends.html')

def digital_transformation(request):
    return render(request, 'insights/digital_transformation.html')

def ai_insights(request):
    return render(request, 'insights/ai_insights.html')

def cloud_insights(request):
    return render(request, 'insights/cloud_insights.html')

def cyber_security_insights(request):
    return render(request, 'insights/cyber_security_insights.html')

# Industry Sectors
def industry_insights(request):
    return render(request, 'insights/industry_insights.html')

def sector_financial(request):
    return render(request, 'insights/sector_financial.html')

def sector_healthcare(request):
    return render(request, 'insights/sector_healthcare.html')

def sector_retail(request):
    return render(request, 'insights/sector_retail.html')

def sector_public(request):
    return render(request, 'insights/sector_public.html')

# Leadership & News
def thought_leadership(request):
    return render(request, 'insights/thought_leadership.html')

def press_releases(request):
    return render(request, 'insights/press_releases.html')

def news(request):
    return render(request, 'insights/news.html')

# Events
def events(request):
    return render(request, 'insights/events.html')

def webinars(request):
    return render(request, 'insights/webinars.html')
