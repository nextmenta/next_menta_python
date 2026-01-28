from django.urls import path
from . import views

app_name = "about"

urlpatterns = [

    # Main About Page
    path("", views.about_home, name="home"),

    # Company Overview
    path("who-we-are/", views.who_we_are, name="who_we_are"),
    path("our-story/", views.our_story, name="our_story"),
    path("history/", views.history, name="history"),

    # Leadership & Governance
    path("leadership/", views.leadership, name="leadership"),
    path("board-of-directors/", views.board_of_directors, name="board_of_directors"),
    path("governance/", views.governance, name="governance"),

    # Culture & People
    path("culture/", views.culture, name="culture"),
    path("life-at-company/", views.life_at_company, name="life_at_company"),
    path("diversity-inclusion/", views.diversity_inclusion, name="diversity_inclusion"),

    # Corporate Responsibility
    path("corporate-responsibility/", views.corporate_responsibility, name="corporate_responsibility"),
    path("sustainability/", views.sustainability, name="sustainability"),
    path("community-impact/", views.community_impact, name="community_impact"),

    # Ethics & Compliance
    path("ethics-and-compliance/", views.ethics_and_compliance, name="ethics_and_compliance"),
    path("code-of-conduct/", views.code_of_conduct, name="code_of_conduct"),
    path("privacy-compliance/", views.privacy_compliance, name="privacy_compliance"),

    # Awards & Recognition
    path("awards/", views.awards, name="awards"),
    path("milestones/", views.milestones, name="milestones"),

    # Global Presence
    path("locations/", views.locations, name="locations"),
    path("global-delivery-centers/", views.global_delivery_centers, name="global_delivery_centers"),

    # Partnerships & Alliances
    path("partners/", views.partners, name="partners"),
    path("technology-alliances/", views.technology_alliances, name="technology_alliances"),

    # Careers-related About info
    path("careers-overview/", views.careers_overview, name="careers_overview"),
    path("talent-development/", views.talent_development, name="talent_development"),

    # About-related Newsroom
    path("news/", views.about_news, name="about_news"),
    path("press-resources/", views.press_resources, name="press_resources"),
]
