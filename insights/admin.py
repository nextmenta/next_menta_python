from django.contrib import admin
from .models import (
    Category, Tag, Author, Article, BlogPost, CaseStudy,
    Report, Whitepaper, Ebook, Podcast, Video,
    Event, Webinar, PressRelease, NewsItem
)


# ============================================
# CATEGORIES & TAGS
# ============================================
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


# ============================================
# AUTHORS
# ============================================
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'email', 'is_active']
    list_filter = ['is_active']
    search_fields = ['name', 'title', 'email']
    prepopulated_fields = {'slug': ('name',)}


# ============================================
# ARTICLES & BLOGS
# ============================================
@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'published_date', 'is_featured', 'is_published']
    list_filter = ['category', 'is_featured', 'is_published', 'published_date']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'excerpt', 'content']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    date_hierarchy = 'published_date'


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'category', 'published_date', 'is_featured', 'is_published']
    list_filter = ['category', 'is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']


# ============================================
# CASE STUDIES
# ============================================
@admin.register(CaseStudy)
class CaseStudyAdmin(admin.ModelAdmin):
    list_display = ['title', 'client_name', 'industry', 'published_date', 'is_featured', 'is_published']
    list_filter = ['industry', 'is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'client_name', 'challenge', 'solution']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    fieldsets = (
        ('Basic Info', {'fields': ('title', 'slug', 'client_name', 'client_logo', 'industry', 'category')}),
        ('Content', {'fields': ('challenge', 'solution', 'results')}),
        ('Metrics', {'fields': (('metric_1_value', 'metric_1_label'), ('metric_2_value', 'metric_2_label'), ('metric_3_value', 'metric_3_label'))}),
        ('Testimonial', {'fields': ('testimonial', 'testimonial_author', 'testimonial_title')}),
        ('Media & Tags', {'fields': ('featured_image', 'tags')}),
        ('Publishing', {'fields': ('published_date', 'is_featured', 'is_published')}),
    )


# ============================================
# RESOURCES
# ============================================
@admin.register(Report)
class ReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'report_type', 'year', 'published_date', 'is_featured', 'is_gated', 'is_published']
    list_filter = ['report_type', 'year', 'is_featured', 'is_gated', 'is_published']
    list_editable = ['is_featured', 'is_gated', 'is_published']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']


@admin.register(Whitepaper)
class WhitepaperAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_date', 'is_featured', 'is_gated', 'is_published']
    list_filter = ['is_featured', 'is_gated', 'is_published']
    list_editable = ['is_featured', 'is_gated', 'is_published']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']


@admin.register(Ebook)
class EbookAdmin(admin.ModelAdmin):
    list_display = ['title', 'author', 'published_date', 'is_featured', 'is_gated', 'is_published']
    list_filter = ['is_featured', 'is_gated', 'is_published']
    list_editable = ['is_featured', 'is_gated', 'is_published']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']


# ============================================
# MEDIA
# ============================================
@admin.register(Podcast)
class PodcastAdmin(admin.ModelAdmin):
    list_display = ['title', 'season_number', 'episode_number', 'host', 'published_date', 'is_featured', 'is_published']
    list_filter = ['season_number', 'is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['guests', 'tags']


@admin.register(Video)
class VideoAdmin(admin.ModelAdmin):
    list_display = ['title', 'video_type', 'speaker', 'duration', 'published_date', 'is_featured', 'is_published']
    list_filter = ['video_type', 'is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']


# ============================================
# EVENTS
# ============================================
@admin.register(Event)
class EventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'event_date', 'location', 'is_virtual', 'is_featured', 'is_published']
    list_filter = ['event_type', 'is_virtual', 'is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'description', 'location']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['tags']
    date_hierarchy = 'event_date'


@admin.register(Webinar)
class WebinarAdmin(admin.ModelAdmin):
    list_display = ['title', 'host', 'event_date', 'is_featured', 'is_published']
    list_filter = ['is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ['speakers', 'tags']


# ============================================
# NEWS & PRESS
# ============================================
@admin.register(PressRelease)
class PressReleaseAdmin(admin.ModelAdmin):
    list_display = ['title', 'published_date', 'location', 'is_featured', 'is_published']
    list_filter = ['is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_date'


@admin.register(NewsItem)
class NewsItemAdmin(admin.ModelAdmin):
    list_display = ['title', 'news_type', 'published_date', 'source', 'is_featured', 'is_published']
    list_filter = ['news_type', 'is_featured', 'is_published']
    list_editable = ['is_featured', 'is_published']
    search_fields = ['title', 'excerpt']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_date'
