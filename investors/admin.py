from django.contrib import admin
from .models import (
    StockInfo, FinancialReport, EarningsRelease, SECFiling, Dividend,
    BoardDirector, BoardCommittee, CorporatePolicy,
    ESGReport, CSRInitiative, InvestorPresentation, InvestorEvent,
    InvestorFAQ, TransferAgentInfo, ShareholderContact
)


# ============================================
# STOCK INFORMATION
# ============================================
@admin.register(StockInfo)
class StockInfoAdmin(admin.ModelAdmin):
    list_display = ['ticker_symbol', 'exchange', 'current_price', 'price_change_percent', 'market_cap', 'last_updated']
    fieldsets = (
        ('Stock Ticker', {
            'fields': ('ticker_symbol', 'exchange', 'current_price', 'price_change', 'price_change_percent')
        }),
        ('52 Week Range', {
            'fields': ('week_52_high', 'week_52_low')
        }),
        ('Market Data', {
            'fields': ('market_cap', 'volume', 'avg_volume', 'pe_ratio', 'eps')
        }),
        ('Key Metrics', {
            'fields': ('annual_revenue', 'revenue_growth', 'net_income', 'income_growth', 'enterprise_clients')
        }),
    )


# ============================================
# FINANCIAL REPORTS
# ============================================
@admin.register(FinancialReport)
class FinancialReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'report_type', 'fiscal_year', 'fiscal_quarter', 'published_date', 'is_active']
    list_filter = ['report_type', 'fiscal_year', 'is_active']
    list_editable = ['is_active']
    search_fields = ['title']
    date_hierarchy = 'published_date'


@admin.register(EarningsRelease)
class EarningsReleaseAdmin(admin.ModelAdmin):
    list_display = ['title', 'fiscal_year', 'fiscal_quarter', 'published_date', 'is_active']
    list_filter = ['fiscal_year', 'is_active']
    list_editable = ['is_active']
    search_fields = ['title', 'headline']
    date_hierarchy = 'published_date'


@admin.register(SECFiling)
class SECFilingAdmin(admin.ModelAdmin):
    list_display = ['filing_type', 'title', 'filing_date', 'is_active']
    list_filter = ['filing_type', 'is_active']
    list_editable = ['is_active']
    search_fields = ['title']
    date_hierarchy = 'filing_date'


# ============================================
# DIVIDENDS
# ============================================
@admin.register(Dividend)
class DividendAdmin(admin.ModelAdmin):
    list_display = ['year', 'quarter', 'amount_per_share', 'declaration_date', 'payment_date', 'is_active']
    list_filter = ['year', 'is_active']
    list_editable = ['is_active']
    ordering = ['-payment_date']


# ============================================
# CORPORATE GOVERNANCE
# ============================================
@admin.register(BoardDirector)
class BoardDirectorAdmin(admin.ModelAdmin):
    list_display = ['name', 'title', 'is_independent', 'is_chair', 'order', 'is_active']
    list_filter = ['is_independent', 'is_chair', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['name', 'title', 'bio']


@admin.register(BoardCommittee)
class BoardCommitteeAdmin(admin.ModelAdmin):
    list_display = ['name', 'chair', 'order', 'is_active']
    list_filter = ['is_active']
    list_editable = ['order', 'is_active']
    filter_horizontal = ['members']


@admin.register(CorporatePolicy)
class CorporatePolicyAdmin(admin.ModelAdmin):
    list_display = ['title', 'policy_type', 'last_updated', 'order', 'is_active']
    list_filter = ['policy_type', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['title']


# ============================================
# ESG
# ============================================
@admin.register(ESGReport)
class ESGReportAdmin(admin.ModelAdmin):
    list_display = ['title', 'report_type', 'year', 'published_date', 'is_active']
    list_filter = ['report_type', 'year', 'is_active']
    list_editable = ['is_active']
    search_fields = ['title']


@admin.register(CSRInitiative)
class CSRInitiativeAdmin(admin.ModelAdmin):
    list_display = ['title', 'category', 'impact_metric', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    list_editable = ['order', 'is_active']


# ============================================
# PRESENTATIONS
# ============================================
@admin.register(InvestorPresentation)
class InvestorPresentationAdmin(admin.ModelAdmin):
    list_display = ['title', 'presentation_type', 'presentation_date', 'is_featured', 'is_active']
    list_filter = ['presentation_type', 'is_featured', 'is_active']
    list_editable = ['is_featured', 'is_active']
    search_fields = ['title', 'event_name']
    date_hierarchy = 'presentation_date'


# ============================================
# EVENTS
# ============================================
@admin.register(InvestorEvent)
class InvestorEventAdmin(admin.ModelAdmin):
    list_display = ['title', 'event_type', 'event_date', 'is_virtual', 'is_upcoming', 'is_active']
    list_filter = ['event_type', 'is_virtual', 'is_upcoming', 'is_active']
    list_editable = ['is_upcoming', 'is_active']
    search_fields = ['title']
    date_hierarchy = 'event_date'


# ============================================
# FAQ
# ============================================
@admin.register(InvestorFAQ)
class InvestorFAQAdmin(admin.ModelAdmin):
    list_display = ['question', 'category', 'order', 'is_active']
    list_filter = ['category', 'is_active']
    list_editable = ['order', 'is_active']
    search_fields = ['question', 'answer']


# ============================================
# SHAREHOLDER SERVICES
# ============================================
@admin.register(TransferAgentInfo)
class TransferAgentInfoAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'phone', 'email', 'website']


@admin.register(ShareholderContact)
class ShareholderContactAdmin(admin.ModelAdmin):
    list_display = ['contact_type', 'name', 'email', 'phone', 'order', 'is_active']
    list_filter = ['contact_type', 'is_active']
    list_editable = ['order', 'is_active']
