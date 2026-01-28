from django.shortcuts import render
from .models import (
    StockInfo, FinancialReport, EarningsRelease, SECFiling, Dividend,
    BoardDirector, BoardCommittee, CorporatePolicy,
    ESGReport, CSRInitiative, InvestorPresentation, InvestorEvent,
    InvestorFAQ, TransferAgentInfo, ShareholderContact
)


def get_stock_info():
    """Helper to get stock info singleton"""
    return StockInfo.get_instance()


# ============================================
# INVESTORS HOME
# ============================================
def investors_home(request):
    stock = get_stock_info()
    context = {
        'stock': stock,
        'latest_report': FinancialReport.objects.filter(is_active=True).first(),
        'upcoming_events': InvestorEvent.objects.filter(is_active=True, is_upcoming=True)[:3],
        'featured_presentations': InvestorPresentation.objects.filter(is_active=True, is_featured=True)[:3],
    }
    return render(request, 'investors/investors_home.html', context)


# ============================================
# FINANCIAL REPORTING
# ============================================
def financials(request):
    context = {
        'stock': get_stock_info(),
        'annual_reports': FinancialReport.objects.filter(report_type='annual', is_active=True)[:5],
        'quarterly_reports': FinancialReport.objects.filter(report_type='quarterly', is_active=True)[:8],
        'earnings_releases': EarningsRelease.objects.filter(is_active=True)[:5],
        'sec_filings': SECFiling.objects.filter(is_active=True)[:5],
    }
    return render(request, 'investors/financials.html', context)


def annual_reports(request):
    context = {
        'stock': get_stock_info(),
        'reports': FinancialReport.objects.filter(report_type='annual', is_active=True),
    }
    return render(request, 'investors/annual_reports.html', context)


def quarterly_results(request):
    context = {
        'stock': get_stock_info(),
        'reports': FinancialReport.objects.filter(report_type='quarterly', is_active=True),
        'earnings': EarningsRelease.objects.filter(is_active=True),
    }
    return render(request, 'investors/quarterly_results.html', context)


def earnings_releases(request):
    context = {
        'stock': get_stock_info(),
        'releases': EarningsRelease.objects.filter(is_active=True),
    }
    return render(request, 'investors/earnings_releases.html', context)


def sec_filings(request):
    context = {
        'stock': get_stock_info(),
        'filings': SECFiling.objects.filter(is_active=True),
        'filing_types': SECFiling.FILING_TYPE_CHOICES,
    }
    return render(request, 'investors/sec_filings.html', context)


# ============================================
# STOCK INFORMATION
# ============================================
def stock(request):
    context = {
        'stock': get_stock_info(),
        'dividends': Dividend.objects.filter(is_active=True)[:4],
    }
    return render(request, 'investors/stock.html', context)


def stock_history(request):
    context = {
        'stock': get_stock_info(),
    }
    return render(request, 'investors/stock_history.html', context)


def dividends(request):
    context = {
        'stock': get_stock_info(),
        'dividends': Dividend.objects.filter(is_active=True),
    }
    return render(request, 'investors/dividends.html', context)


# ============================================
# CORPORATE GOVERNANCE
# ============================================
def governance(request):
    context = {
        'stock': get_stock_info(),
        'directors': BoardDirector.objects.filter(is_active=True)[:4],
        'committees': BoardCommittee.objects.filter(is_active=True),
        'policies': CorporatePolicy.objects.filter(is_active=True)[:4],
    }
    return render(request, 'investors/governance.html', context)


def board_of_directors(request):
    context = {
        'stock': get_stock_info(),
        'directors': BoardDirector.objects.filter(is_active=True),
        'chair': BoardDirector.objects.filter(is_chair=True, is_active=True).first(),
    }
    return render(request, 'investors/board_of_directors.html', context)


def board_committees(request):
    context = {
        'stock': get_stock_info(),
        'committees': BoardCommittee.objects.filter(is_active=True),
    }
    return render(request, 'investors/board_committees.html', context)


def corporate_policies(request):
    context = {
        'stock': get_stock_info(),
        'policies': CorporatePolicy.objects.filter(is_active=True),
    }
    return render(request, 'investors/corporate_policies.html', context)


# ============================================
# ESG
# ============================================
def esg(request):
    context = {
        'stock': get_stock_info(),
        'reports': ESGReport.objects.filter(is_active=True)[:4],
        'initiatives': CSRInitiative.objects.filter(is_active=True)[:6],
    }
    return render(request, 'investors/esg.html', context)


def sustainability_reports(request):
    context = {
        'stock': get_stock_info(),
        'reports': ESGReport.objects.filter(report_type='sustainability', is_active=True),
        'all_reports': ESGReport.objects.filter(is_active=True),
    }
    return render(request, 'investors/sustainability_reports.html', context)


def csr(request):
    context = {
        'stock': get_stock_info(),
        'initiatives': CSRInitiative.objects.filter(is_active=True),
        'reports': ESGReport.objects.filter(report_type='csr', is_active=True),
    }
    return render(request, 'investors/csr.html', context)


# ============================================
# PRESENTATIONS & RESOURCES
# ============================================
def presentations(request):
    context = {
        'stock': get_stock_info(),
        'presentations': InvestorPresentation.objects.filter(is_active=True),
        'featured': InvestorPresentation.objects.filter(is_featured=True, is_active=True)[:3],
    }
    return render(request, 'investors/presentations.html', context)


def investor_resources(request):
    context = {
        'stock': get_stock_info(),
        'presentations': InvestorPresentation.objects.filter(is_active=True)[:6],
        'reports': FinancialReport.objects.filter(is_active=True)[:4],
        'faqs': InvestorFAQ.objects.filter(is_active=True)[:5],
    }
    return render(request, 'investors/investor_resources.html', context)


def investor_faq(request):
    context = {
        'stock': get_stock_info(),
        'faqs': InvestorFAQ.objects.filter(is_active=True),
        'categories': InvestorFAQ.CATEGORY_CHOICES,
    }
    return render(request, 'investors/investor_faq.html', context)


# ============================================
# INVESTOR EVENTS
# ============================================
def investor_events(request):
    context = {
        'stock': get_stock_info(),
        'upcoming_events': InvestorEvent.objects.filter(is_active=True, is_upcoming=True),
        'past_events': InvestorEvent.objects.filter(is_active=True, is_upcoming=False)[:10],
    }
    return render(request, 'investors/investor_events.html', context)


def webcasts(request):
    context = {
        'stock': get_stock_info(),
        'events': InvestorEvent.objects.filter(event_type='webcast', is_active=True),
        'earnings_calls': InvestorEvent.objects.filter(event_type='earnings_call', is_active=True),
    }
    return render(request, 'investors/webcasts.html', context)


def conference_calls(request):
    context = {
        'stock': get_stock_info(),
        'calls': InvestorEvent.objects.filter(event_type='earnings_call', is_active=True),
    }
    return render(request, 'investors/conference_calls.html', context)


# ============================================
# SHAREHOLDER SERVICES
# ============================================
def shareholder_info(request):
    context = {
        'stock': get_stock_info(),
        'transfer_agent': TransferAgentInfo.get_instance(),
        'contacts': ShareholderContact.objects.filter(is_active=True),
        'faqs': InvestorFAQ.objects.filter(category='stock', is_active=True)[:5],
    }
    return render(request, 'investors/shareholder_info.html', context)


def transfer_agent(request):
    context = {
        'stock': get_stock_info(),
        'transfer_agent': TransferAgentInfo.get_instance(),
    }
    return render(request, 'investors/transfer_agent.html', context)


def shareholder_contacts(request):
    context = {
        'stock': get_stock_info(),
        'contacts': ShareholderContact.objects.filter(is_active=True),
        'ir_contacts': ShareholderContact.objects.filter(contact_type='ir', is_active=True),
    }
    return render(request, 'investors/shareholder_contacts.html', context)
