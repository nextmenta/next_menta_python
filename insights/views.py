from django.shortcuts import render, get_object_or_404
from django.utils import timezone
from .models import (
    Category, Tag, Author, Article, BlogPost, CaseStudy,
    Report, Whitepaper, Ebook, Podcast, Video,
    Event, Webinar, PressRelease, NewsItem
)


def get_featured_content():
    """Helper to get featured content for homepage and sidebars"""
    return {
        'featured_articles': Article.objects.filter(is_published=True, is_featured=True)[:3],
        'featured_case_studies': CaseStudy.objects.filter(is_published=True, is_featured=True)[:3],
        'latest_news': NewsItem.objects.filter(is_published=True)[:3],
    }


# ============================================
# MAIN
# ============================================
def insights_home(request):
    context = {
        'featured_articles': Article.objects.filter(is_published=True, is_featured=True)[:4],
        'latest_articles': Article.objects.filter(is_published=True)[:6],
        'featured_case_studies': CaseStudy.objects.filter(is_published=True, is_featured=True)[:3],
        'latest_reports': Report.objects.filter(is_published=True)[:4],
        'featured_videos': Video.objects.filter(is_published=True, is_featured=True)[:3],
        'upcoming_events': Event.objects.filter(is_published=True, event_date__gte=timezone.now().date())[:3],
        'upcoming_webinars': Webinar.objects.filter(is_published=True, event_date__gte=timezone.now())[:3],
        'latest_news': NewsItem.objects.filter(is_published=True)[:4],
        'categories': Category.objects.filter(is_active=True),
    }
    return render(request, 'insights/insights_home.html', context)


# ============================================
# CONTENT
# ============================================
def articles(request):
    category_slug = request.GET.get('category')
    articles_qs = Article.objects.filter(is_published=True)
    
    if category_slug:
        articles_qs = articles_qs.filter(category__slug=category_slug)
    
    context = {
        'articles': articles_qs,
        'featured_articles': Article.objects.filter(is_published=True, is_featured=True)[:3],
        'categories': Category.objects.filter(is_active=True),
        'selected_category': category_slug,
    }
    return render(request, 'insights/articles.html', context)


def article_detail(request, article_id=None, slug=None):
    if slug:
        article = get_object_or_404(Article, slug=slug, is_published=True)
    else:
        article = get_object_or_404(Article, id=article_id, is_published=True)
    
    related_articles = Article.objects.filter(
        is_published=True, category=article.category
    ).exclude(id=article.id)[:3]
    
    context = {
        'article': article,
        'related_articles': related_articles,
    }
    return render(request, 'insights/article_detail.html', context)


def case_studies(request):
    industry = request.GET.get('industry')
    case_studies_qs = CaseStudy.objects.filter(is_published=True)
    
    if industry:
        case_studies_qs = case_studies_qs.filter(industry__icontains=industry)
    
    industries = CaseStudy.objects.filter(is_published=True).values_list('industry', flat=True).distinct()
    
    context = {
        'case_studies': case_studies_qs,
        'featured_case_studies': CaseStudy.objects.filter(is_published=True, is_featured=True)[:2],
        'industries': industries,
        'selected_industry': industry,
    }
    return render(request, 'insights/case_studies.html', context)


def case_study_detail(request, case_id=None, slug=None):
    if slug:
        case_study = get_object_or_404(CaseStudy, slug=slug, is_published=True)
    else:
        case_study = get_object_or_404(CaseStudy, id=case_id, is_published=True)
    
    related_case_studies = CaseStudy.objects.filter(
        is_published=True, industry=case_study.industry
    ).exclude(id=case_study.id)[:3]
    
    context = {
        'case_study': case_study,
        'related_case_studies': related_case_studies,
    }
    return render(request, 'insights/case_study_detail.html', context)


# ============================================
# RESOURCES
# ============================================
def reports(request):
    report_type = request.GET.get('type')
    year = request.GET.get('year')
    reports_qs = Report.objects.filter(is_published=True)
    
    if report_type:
        reports_qs = reports_qs.filter(report_type=report_type)
    if year:
        reports_qs = reports_qs.filter(year=year)
    
    years = Report.objects.filter(is_published=True).values_list('year', flat=True).distinct().order_by('-year')
    
    context = {
        'reports': reports_qs,
        'featured_reports': Report.objects.filter(is_published=True, is_featured=True)[:3],
        'report_types': Report.REPORT_TYPES,
        'years': years,
        'selected_type': report_type,
        'selected_year': year,
    }
    return render(request, 'insights/reports.html', context)


def whitepapers(request):
    context = {
        'whitepapers': Whitepaper.objects.filter(is_published=True),
        'featured_whitepapers': Whitepaper.objects.filter(is_published=True, is_featured=True)[:3],
        'categories': Category.objects.filter(is_active=True),
    }
    return render(request, 'insights/whitepapers.html', context)


def ebooks(request):
    context = {
        'ebooks': Ebook.objects.filter(is_published=True),
        'featured_ebooks': Ebook.objects.filter(is_published=True, is_featured=True)[:3],
        'categories': Category.objects.filter(is_active=True),
    }
    return render(request, 'insights/ebooks.html', context)


# ============================================
# KNOWLEDGE BASE
# ============================================
def blogs(request):
    category_slug = request.GET.get('category')
    blogs_qs = BlogPost.objects.filter(is_published=True)
    
    if category_slug:
        blogs_qs = blogs_qs.filter(category__slug=category_slug)
    
    context = {
        'blogs': blogs_qs,
        'featured_blogs': BlogPost.objects.filter(is_published=True, is_featured=True)[:3],
        'categories': Category.objects.filter(is_active=True),
        'selected_category': category_slug,
    }
    return render(request, 'insights/blogs.html', context)


def innovation(request):
    context = {
        'articles': Article.objects.filter(is_published=True, category__slug='innovation')[:12],
        'videos': Video.objects.filter(is_published=True, category__slug='innovation')[:4],
        'reports': Report.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/innovation.html', context)


def research(request):
    context = {
        'reports': Report.objects.filter(is_published=True, report_type='research'),
        'whitepapers': Whitepaper.objects.filter(is_published=True)[:6],
        'articles': Article.objects.filter(is_published=True)[:6],
    }
    return render(request, 'insights/research.html', context)


# ============================================
# MEDIA
# ============================================
def podcasts(request):
    context = {
        'podcasts': Podcast.objects.filter(is_published=True),
        'featured_podcasts': Podcast.objects.filter(is_published=True, is_featured=True)[:2],
        'latest_episode': Podcast.objects.filter(is_published=True).first(),
    }
    return render(request, 'insights/podcasts.html', context)


def videos(request):
    video_type = request.GET.get('type')
    videos_qs = Video.objects.filter(is_published=True)
    
    if video_type:
        videos_qs = videos_qs.filter(video_type=video_type)
    
    context = {
        'videos': videos_qs,
        'featured_videos': Video.objects.filter(is_published=True, is_featured=True)[:3],
        'video_types': Video.VIDEO_TYPES,
        'selected_type': video_type,
    }
    return render(request, 'insights/videos.html', context)


# ============================================
# TECHNOLOGY INSIGHTS
# ============================================
def tech_trends(request):
    context = {
        'articles': Article.objects.filter(is_published=True, category__slug='technology')[:12],
        'reports': Report.objects.filter(is_published=True)[:4],
        'videos': Video.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/tech_trends.html', context)


def digital_transformation(request):
    context = {
        'articles': Article.objects.filter(is_published=True, category__slug='digital-transformation')[:12],
        'case_studies': CaseStudy.objects.filter(is_published=True)[:4],
        'whitepapers': Whitepaper.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/digital_transformation.html', context)


def ai_insights(request):
    context = {
        'articles': Article.objects.filter(is_published=True, category__slug='ai')[:12],
        'reports': Report.objects.filter(is_published=True)[:4],
        'videos': Video.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/ai_insights.html', context)


def cloud_insights(request):
    context = {
        'articles': Article.objects.filter(is_published=True, category__slug='cloud')[:12],
        'case_studies': CaseStudy.objects.filter(is_published=True)[:4],
        'whitepapers': Whitepaper.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/cloud_insights.html', context)


def cyber_security_insights(request):
    context = {
        'articles': Article.objects.filter(is_published=True, category__slug='cybersecurity')[:12],
        'reports': Report.objects.filter(is_published=True)[:4],
        'whitepapers': Whitepaper.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/cyber_security_insights.html', context)


# ============================================
# INDUSTRY SECTORS
# ============================================
def industry_insights(request):
    context = {
        'case_studies': CaseStudy.objects.filter(is_published=True)[:6],
        'articles': Article.objects.filter(is_published=True)[:6],
        'reports': Report.objects.filter(is_published=True, report_type='industry')[:4],
    }
    return render(request, 'insights/industry_insights.html', context)


def sector_financial(request):
    context = {
        'case_studies': CaseStudy.objects.filter(is_published=True, industry__icontains='financial')[:4],
        'articles': Article.objects.filter(is_published=True)[:6],
        'reports': Report.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/sector_financial.html', context)


def sector_healthcare(request):
    context = {
        'case_studies': CaseStudy.objects.filter(is_published=True, industry__icontains='healthcare')[:4],
        'articles': Article.objects.filter(is_published=True)[:6],
        'reports': Report.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/sector_healthcare.html', context)


def sector_retail(request):
    context = {
        'case_studies': CaseStudy.objects.filter(is_published=True, industry__icontains='retail')[:4],
        'articles': Article.objects.filter(is_published=True)[:6],
        'reports': Report.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/sector_retail.html', context)


def sector_public(request):
    context = {
        'case_studies': CaseStudy.objects.filter(is_published=True, industry__icontains='public')[:4],
        'articles': Article.objects.filter(is_published=True)[:6],
        'reports': Report.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/sector_public.html', context)


# ============================================
# LEADERSHIP & NEWS
# ============================================
def thought_leadership(request):
    context = {
        'articles': Article.objects.filter(is_published=True, is_featured=True)[:8],
        'authors': Author.objects.filter(is_active=True)[:6],
        'podcasts': Podcast.objects.filter(is_published=True)[:4],
    }
    return render(request, 'insights/thought_leadership.html', context)


def press_releases(request):
    year = request.GET.get('year')
    releases_qs = PressRelease.objects.filter(is_published=True)
    
    if year:
        releases_qs = releases_qs.filter(published_date__year=year)
    
    years = PressRelease.objects.filter(is_published=True).dates('published_date', 'year', order='DESC')
    
    context = {
        'press_releases': releases_qs,
        'years': [d.year for d in years],
        'selected_year': year,
    }
    return render(request, 'insights/press_releases.html', context)


def news(request):
    news_type = request.GET.get('type')
    news_qs = NewsItem.objects.filter(is_published=True)
    
    if news_type:
        news_qs = news_qs.filter(news_type=news_type)
    
    context = {
        'news_items': news_qs,
        'featured_news': NewsItem.objects.filter(is_published=True, is_featured=True)[:3],
        'news_types': NewsItem.NEWS_TYPES,
        'selected_type': news_type,
    }
    return render(request, 'insights/news.html', context)


# ============================================
# EVENTS
# ============================================
def events(request):
    today = timezone.now().date()
    
    context = {
        'upcoming_events': Event.objects.filter(is_published=True, event_date__gte=today),
        'past_events': Event.objects.filter(is_published=True, event_date__lt=today)[:10],
        'featured_events': Event.objects.filter(is_published=True, is_featured=True, event_date__gte=today)[:2],
    }
    return render(request, 'insights/events.html', context)


def webinars(request):
    now = timezone.now()
    
    context = {
        'upcoming_webinars': Webinar.objects.filter(is_published=True, event_date__gte=now),
        'past_webinars': Webinar.objects.filter(is_published=True, event_date__lt=now)[:10],
        'featured_webinars': Webinar.objects.filter(is_published=True, is_featured=True)[:2],
    }
    return render(request, 'insights/webinars.html', context)
