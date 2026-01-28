from django.contrib import admin
from .models import (
    JobCategory, JobLocation, Job,
    BenefitCategory, Benefit,
    CareerPath, LearningProgram,
    HiringStage, EmployeeTestimonial,
    CareerEvent, CareerFAQCategory, CareerFAQ,
    DiversityInitiative, CultureValue, OfficePhoto,
    JobApplication
)


# ============================================
# JOB LISTINGS
# ============================================
@admin.register(JobCategory)
class JobCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ['name']


@admin.register(JobLocation)
class JobLocationAdmin(admin.ModelAdmin):
    list_display = ['city', 'country', 'region', 'is_remote', 'is_active']
    list_filter = ['country', 'is_remote', 'is_active']
    search_fields = ['city', 'country']


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'location', 'employment_type', 'experience_level', 'posted_date', 'is_featured', 'is_active']
    list_filter = ['category', 'employment_type', 'experience_level', 'is_featured', 'is_active', 'posted_date']
    search_fields = ['title', 'description']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'posted_date'
    readonly_fields = ['posted_date', 'views_count']
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'location', 'employment_type', 'experience_level')
        }),
        ('Job Details', {
            'fields': ('description', 'responsibilities', 'requirements', 'nice_to_have')
        }),
        ('Compensation', {
            'fields': ('salary_min', 'salary_max', 'salary_currency'),
            'classes': ('collapse',)
        }),
        ('Metadata', {
            'fields': ('posted_date', 'application_deadline', 'is_featured', 'is_active', 'views_count')
        }),
    )


# ============================================
# BENEFITS
# ============================================
@admin.register(BenefitCategory)
class BenefitCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'icon', 'order']
    list_editable = ['order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Benefit)
class BenefitAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'description']


# ============================================
# CAREER PATHS
# ============================================
@admin.register(CareerPath)
class CareerPathAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description']


# ============================================
# LEARNING & DEVELOPMENT
# ============================================
@admin.register(LearningProgram)
class LearningProgramAdmin(admin.ModelAdmin):
    list_display = ['title', 'program_type', 'duration', 'order', 'is_active']
    list_filter = ['program_type', 'is_active']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description']


# ============================================
# HIRING PROCESS
# ============================================
@admin.register(HiringStage)
class HiringStageAdmin(admin.ModelAdmin):
    list_display = ['order', 'title', 'duration', 'is_active']
    list_editable = ['is_active']
    search_fields = ['title', 'description']


# ============================================
# TESTIMONIALS
# ============================================
@admin.register(EmployeeTestimonial)
class EmployeeTestimonialAdmin(admin.ModelAdmin):
    list_display = ['employee_name', 'job_title', 'department', 'years_at_company', 'is_featured', 'is_active']
    list_filter = ['department', 'is_featured', 'is_active']
    search_fields = ['employee_name', 'job_title', 'testimonial']
    readonly_fields = ['created_at']


# ============================================
# EVENTS
# ============================================
@admin.register(CareerEvent)
class CareerEventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'event_date', 'location', 'is_virtual', 'is_featured', 'is_active']
    list_filter = ['event_type', 'is_virtual', 'is_featured', 'is_active']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'event_date'
    search_fields = ['title', 'description']


# ============================================
# FAQS
# ============================================
@admin.register(CareerFAQCategory)
class CareerFAQCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug', 'order']
    list_editable = ['order']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(CareerFAQ)
class CareerFAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['question', 'answer']


# ============================================
# DIVERSITY & CULTURE
# ============================================
@admin.register(DiversityInitiative)
class DiversityInitiativeAdmin(admin.ModelAdmin):
    list_display = ['title', 'impact', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('title',)}
    search_fields = ['title', 'description']


@admin.register(CultureValue)
class CultureValueAdmin(admin.ModelAdmin):
    list_display = ['title', 'icon', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'description']


@admin.register(OfficePhoto)
class OfficePhotoAdmin(admin.ModelAdmin):
    list_display = ['title', 'location', 'category', 'order', 'is_active']
    list_filter = ['location', 'category', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title', 'description']


# ============================================
# JOB APPLICATIONS
# ============================================
@admin.register(JobApplication)
class JobApplicationAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'email', 'job', 'status', 'submitted_at']
    list_filter = ['status', 'job__category', 'submitted_at']
    search_fields = ['first_name', 'last_name', 'email', 'job__title']
    readonly_fields = ['submitted_at', 'updated_at']
    date_hierarchy = 'submitted_at'
    
    fieldsets = (
        ('Applicant Information', {
            'fields': ('first_name', 'last_name', 'email', 'phone')
        }),
        ('Professional Background', {
            'fields': ('current_company', 'current_position', 'years_of_experience')
        }),
        ('Application Details', {
            'fields': ('job', 'resume', 'cover_letter', 'portfolio_url', 'linkedin_url')
        }),
        ('Additional Information', {
            'fields': ('how_did_you_hear', 'available_start_date', 'salary_expectation')
        }),
        ('Status & Notes', {
            'fields': ('status', 'notes', 'submitted_at', 'updated_at')
        }),
    )
    
    def full_name(self, obj):
        return obj.full_name
    full_name.short_description = 'Name'
