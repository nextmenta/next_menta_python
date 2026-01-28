from django.contrib import admin
from .models import (
    CompanyInfo, CoreValue, LeadershipCategory, TeamMember, BoardCommittee,
    Milestone, Award, Location, Partner, CorporateResponsibilityArea,
    CSRInitiative, CultureValue, DiversityMetric, EmployeeBenefit,
    EthicsPolicy, NewsCategory, NewsArticle, PressResource,
    CareerBenefit, LearningProgram, ExpertiseArea
)


# ============================================
# COMPANY INFO
# ============================================
@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ['name', 'tagline', 'founded_year']
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'tagline', 'description', 'founded_year')
        }),
        ('Mission & Vision', {
            'fields': ('mission', 'vision')
        }),
        ('Statistics', {
            'fields': ('clients_count', 'countries_count', 'employees_count', 'years_experience')
        }),
    )


@admin.register(CoreValue)
class CoreValueAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['is_active']
    search_fields = ['title']


# ============================================
# LEADERSHIP
# ============================================
@admin.register(LeadershipCategory)
class LeadershipCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'order']
    list_editable = ['order']


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'category', 'location', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']
    search_fields = ['name', 'title', 'bio']


@admin.register(BoardCommittee)
class BoardCommitteeAdmin(admin.ModelAdmin):
    list_display = ['name', 'chair', 'order', 'is_active']
    list_editable = ['order', 'is_active']


# ============================================
# HISTORY & AWARDS
# ============================================
@admin.register(Milestone)
class MilestoneAdmin(admin.ModelAdmin):
    list_display = ['year', 'title', 'is_major', 'is_active']
    list_editable = ['is_major', 'is_active']
    list_filter = ['is_major', 'is_active']
    ordering = ['-year']


@admin.register(Award)
class AwardAdmin(admin.ModelAdmin):
    list_display = ['title', 'organization', 'year', 'is_active']
    list_editable = ['is_active']
    list_filter = ['year', 'is_active']
    ordering = ['-year']


# ============================================
# LOCATIONS & PARTNERS
# ============================================
@admin.register(Location)
class LocationAdmin(admin.ModelAdmin):
    list_display = ['name', 'city', 'country', 'location_type', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['location_type', 'country', 'is_active']
    search_fields = ['name', 'city', 'country']


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ['name', 'partner_type', 'partnership_level', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['partner_type', 'is_active']
    search_fields = ['name']


# ============================================
# CORPORATE RESPONSIBILITY
# ============================================
@admin.register(CorporateResponsibilityArea)
class CorporateResponsibilityAreaAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('title',)}


class CSRInitiativeInline(admin.TabularInline):
    model = CSRInitiative
    extra = 1


@admin.register(CSRInitiative)
class CSRInitiativeAdmin(admin.ModelAdmin):
    list_display = ['title', 'area', 'is_active']
    list_filter = ['area', 'is_active']


# ============================================
# CULTURE & DIVERSITY
# ============================================
@admin.register(CultureValue)
class CultureValueAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(DiversityMetric)
class DiversityMetricAdmin(admin.ModelAdmin):
    list_display = ['title', 'value', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(EmployeeBenefit)
class EmployeeBenefitAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['category', 'is_active']


# ============================================
# ETHICS & COMPLIANCE
# ============================================
@admin.register(EthicsPolicy)
class EthicsPolicyAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'order', 'is_active', 'updated_at']
    list_editable = ['order', 'is_active']
    prepopulated_fields = {'slug': ('title',)}


# ============================================
# NEWS & PRESS
# ============================================
@admin.register(NewsCategory)
class NewsCategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    prepopulated_fields = {'slug': ('name',)}


@admin.register(NewsArticle)
class NewsArticleAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'published_date', 'is_featured', 'is_active']
    list_editable = ['is_featured', 'is_active']
    list_filter = ['category', 'is_featured', 'is_active', 'published_date']
    search_fields = ['title', 'content']
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_date'


@admin.register(PressResource)
class PressResourceAdmin(admin.ModelAdmin):
    list_display = ['title', 'resource_type', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['resource_type', 'is_active']


# ============================================
# CAREERS
# ============================================
@admin.register(CareerBenefit)
class CareerBenefitAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']


@admin.register(LearningProgram)
class LearningProgramAdmin(admin.ModelAdmin):
    list_display = ['title', 'program_type', 'duration', 'order', 'is_active']
    list_editable = ['order', 'is_active']
    list_filter = ['program_type', 'is_active']


# ============================================
# EXPERTISE
# ============================================
@admin.register(ExpertiseArea)
class ExpertiseAreaAdmin(admin.ModelAdmin):
    list_display = ['title', 'order', 'is_active']
    list_editable = ['order', 'is_active']
