from django.urls import path
from . import views

app_name = "insights"

urlpatterns = [

    # Home
    path("", views.insights_home, name="home"),

    # Content
    path("articles/", views.articles, name="articles"),
    path("articles/<int:article_id>/", views.article_detail, name="article_detail"),
    path("articles/<slug:slug>/", views.article_detail, name="article_detail_slug"),
    
    path("case-studies/", views.case_studies, name="case_studies"),
    path("case-studies/<int:case_id>/", views.case_study_detail, name="case_study_detail"),
    path("case-studies/<slug:slug>/", views.case_study_detail, name="case_study_detail_slug"),

    # Resources
    path("reports/", views.reports, name="reports"),
    path("whitepapers/", views.whitepapers, name="whitepapers"),
    path("ebooks/", views.ebooks, name="ebooks"),

    # Knowledge Base
    path("blogs/", views.blogs, name="blogs"),
    path("innovation/", views.innovation, name="innovation"),
    path("research/", views.research, name="research"),

    # Media
    path("podcasts/", views.podcasts, name="podcasts"),
    path("videos/", views.videos, name="videos"),

    # Technology Insights
    path("tech-trends/", views.tech_trends, name="tech_trends"),
    path("digital-transformation/", views.digital_transformation, name="digital_transformation"),
    path("ai-insights/", views.ai_insights, name="ai_insights"),
    path("cloud-insights/", views.cloud_insights, name="cloud_insights"),
    path("cyber-security-insights/", views.cyber_security_insights, name="cyber_security_insights"),

    # Industry Sectors
    path("industry-insights/", views.industry_insights, name="industry_insights"),
    path("sector-financial/", views.sector_financial, name="sector_financial"),
    path("sector-healthcare/", views.sector_healthcare, name="sector_healthcare"),
    path("sector-retail/", views.sector_retail, name="sector_retail"),
    path("sector-public/", views.sector_public, name="sector_public"),

    # Thought Leadership
    path("thought-leadership/", views.thought_leadership, name="thought_leadership"),

    # Press & News
    path("press-releases/", views.press_releases, name="press_releases"),
    path("news/", views.news, name="news"),

    # Events
    path("events/", views.events, name="events"),
    path("webinars/", views.webinars, name="webinars"),
]
