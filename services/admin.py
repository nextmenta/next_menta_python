from django.contrib import admin
from .models import (
    ServiceCategory, Service, ServiceProcess, ServiceDeliverable,
    ServiceCaseStudy, ServiceFAQ, ServiceTestimonial,
    ServicesPageSettings, WhyChoosePoint,
    ClientLogo, Award, ServicePackage, ServiceResource
)


# ============================================
# SERVICE CATEGORIES
# ============================================
@admin.register(ServiceCategory)
class ServiceCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'is_active', 'services_count']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description']
    list_filter = ['is_active']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('name', 'slug', 'description', 'short_description', 'icon')
        }),
        ('Hero Content', {
            'fields': ('hero_title', 'hero_description'),
            'classes': ('collapse',)
        }),
        ('Statistics', {
            'fields': (
                ('stat_1_value', 'stat_1_label'),
                ('stat_2_value', 'stat_2_label'),
                ('stat_3_value', 'stat_3_label'),
                ('stat_4_value', 'stat_4_label'),
            ),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('order', 'is_active')
        }),
    )
    
    def services_count(self, obj):
        return obj.services.count()
    services_count.short_description = 'Services'


# ============================================
# SERVICES
# ============================================
class ServiceProcessInline(admin.TabularInline):
    model = ServiceProcess
    extra = 1
    fields = ['title', 'description', 'icon', 'order']


class ServiceDeliverableInline(admin.TabularInline):
    model = ServiceDeliverable
    extra = 1
    fields = ['title', 'description', 'icon', 'order']


class ServiceFAQInline(admin.TabularInline):
    model = ServiceFAQ
    extra = 1
    fields = ['question', 'answer', 'order', 'is_active']


class ServiceTestimonialInline(admin.StackedInline):
    model = ServiceTestimonial
    extra = 0
    fields = ['client_name', 'client_title', 'client_company', 'quote', 'is_featured', 'order']


class ServiceCaseStudyInline(admin.StackedInline):
    model = ServiceCaseStudy
    extra = 0
    fields = ['title', 'client_name', 'industry', 'challenge', 'solution', 'results', 'is_featured', 'order']


class ServicePackageInline(admin.TabularInline):
    model = ServicePackage
    extra = 0
    fields = ['name', 'description', 'price_display', 'is_popular', 'cta_text', 'order', 'is_active']


class ServiceResourceInline(admin.TabularInline):
    model = ServiceResource
    extra = 0
    fields = ['title', 'resource_type', 'description', 'requires_email', 'order', 'is_active']


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['name', 'category', 'order', 'is_featured', 'is_active']
    list_filter = ['category', 'is_featured', 'is_active']
    list_editable = ['order', 'is_featured', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name', 'description', 'short_description']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('category', 'name', 'slug', 'short_description', 'description', 'icon')
        }),
        ('Hero Section', {
            'fields': ('hero_title', 'hero_description', 'hero_video_url', 'hero_background_image'),
            'classes': ('collapse',)
        }),
        ('Detail Content', {
            'fields': ('overview', 'key_features', 'benefits', 'use_cases', 'technologies', 'target_audience', 'engagement_models'),
        }),
        ('Statistics', {
            'fields': (
                ('stat_1_value', 'stat_1_label'),
                ('stat_2_value', 'stat_2_label'),
                ('stat_3_value', 'stat_3_label'),
                ('stat_4_value', 'stat_4_label'),
            ),
            'classes': ('collapse',)
        }),
        ('SEO', {
            'fields': ('meta_title', 'meta_description'),
            'classes': ('collapse',)
        }),
        ('Display Options', {
            'fields': ('show_packages', 'show_resources', 'show_quick_contact'),
            'classes': ('collapse',)
        }),
        ('Settings', {
            'fields': ('order', 'is_featured', 'is_active')
        }),
    )
    
    inlines = [ServiceProcessInline, ServiceDeliverableInline, ServicePackageInline, ServiceResourceInline, ServiceFAQInline, ServiceTestimonialInline, ServiceCaseStudyInline]


# ============================================
# SERVICE PROCESS
# ============================================
@admin.register(ServiceProcess)
class ServiceProcessAdmin(admin.ModelAdmin):
    list_display = ['title', 'service', 'order']
    list_filter = ['service__category', 'service']
    search_fields = ['title', 'service__name']
    list_editable = ['order']


# ============================================
# SERVICE DELIVERABLES
# ============================================
@admin.register(ServiceDeliverable)
class ServiceDeliverableAdmin(admin.ModelAdmin):
    list_display = ['title', 'service', 'order']
    list_filter = ['service__category', 'service']
    search_fields = ['title', 'service__name']
    list_editable = ['order']


# ============================================
# SERVICE CASE STUDIES
# ============================================
@admin.register(ServiceCaseStudy)
class ServiceCaseStudyAdmin(admin.ModelAdmin):
    list_display = ['title', 'service', 'client_name', 'industry', 'is_featured', 'order']
    list_filter = ['service__category', 'service', 'is_featured']
    search_fields = ['title', 'client_name', 'service__name']
    list_editable = ['is_featured', 'order']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('service', 'title', 'client_name', 'industry', 'image')
        }),
        ('Content', {
            'fields': ('challenge', 'solution', 'results')
        }),
        ('Metrics', {
            'fields': (
                ('metric_1_value', 'metric_1_label'),
                ('metric_2_value', 'metric_2_label'),
                ('metric_3_value', 'metric_3_label'),
            )
        }),
        ('Settings', {
            'fields': ('is_featured', 'order')
        }),
    )


# ============================================
# SERVICE FAQ
# ============================================
@admin.register(ServiceFAQ)
class ServiceFAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'service', 'order', 'is_active']
    list_filter = ['service__category', 'service', 'is_active']
    search_fields = ['question', 'answer', 'service__name']
    list_editable = ['order', 'is_active']


# ============================================
# SERVICE TESTIMONIALS
# ============================================
@admin.register(ServiceTestimonial)
class ServiceTestimonialAdmin(admin.ModelAdmin):
    list_display = ['client_name', 'client_company', 'service', 'is_featured', 'order']
    list_filter = ['service__category', 'service', 'is_featured']
    search_fields = ['client_name', 'client_company', 'quote', 'service__name']
    list_editable = ['is_featured', 'order']


# ============================================
# SERVICES PAGE SETTINGS
# ============================================
@admin.register(ServicesPageSettings)
class ServicesPageSettingsAdmin(admin.ModelAdmin):
    list_display = ['__str__']
    
    fieldsets = (
        ('Hero Section', {
            'fields': ('hero_title', 'hero_description', 'hero_video_url', 'hero_background_image')
        }),
        ('Statistics', {
            'fields': (
                ('stat_1_value', 'stat_1_label'),
                ('stat_2_value', 'stat_2_label'),
                ('stat_3_value', 'stat_3_label'),
                ('stat_4_value', 'stat_4_label'),
            )
        }),
        ('Client Logos Section', {
            'fields': ('show_client_logos', 'client_logos_title')
        }),
        ('Awards Section', {
            'fields': ('show_awards', 'awards_title')
        }),
        ('Why Choose Section', {
            'fields': ('why_choose_title', 'why_choose_description')
        }),
        ('CTA Section', {
            'fields': ('cta_title', 'cta_description')
        }),
        ('Contact Form', {
            'fields': ('show_quick_contact', 'quick_contact_title')
        }),
    )
    
    def has_add_permission(self, request):
        # Prevent adding more than one instance
        return not ServicesPageSettings.objects.exists()
    
    def has_delete_permission(self, request, obj=None):
        return False


# ============================================
# WHY CHOOSE POINTS
# ============================================
@admin.register(WhyChoosePoint)
class WhyChoosePointAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'description']


# ============================================
# CLIENT LOGOS
# ============================================
@admin.register(ClientLogo)
class ClientLogoAdmin(admin.ModelAdmin):
    list_display = ['name', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['name']


# ============================================
# AWARDS & CERTIFICATIONS
# ============================================
@admin.register(Award)
class AwardAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'year', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'organization']
    list_filter = ['year', 'is_active']


# ============================================
# SERVICE PACKAGES
# ============================================
@admin.register(ServicePackage)
class ServicePackageAdmin(admin.ModelAdmin):
    list_display = ['name', 'service', 'price_display', 'is_popular', 'order', 'is_active']
    list_editable = ['order', 'is_popular', 'is_active']
    list_filter = ['service__category', 'is_popular', 'is_active']
    search_fields = ['name', 'service__name']


# ============================================
# SERVICE RESOURCES
# ============================================
@admin.register(ServiceResource)
class ServiceResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'service', 'resource_type', 'download_count', 'is_active']
    list_editable = ['is_active']
    list_filter = ['resource_type', 'requires_email', 'is_active']
    search_fields = ['title', 'service__name']
