from django.urls import path
from . import views

app_name = "investors"

urlpatterns = [

    # Investors Home
    path("", views.investors_home, name="home"),

    # Financial Reporting
    path("financials/", views.financials, name="financials"),
    path("annual-reports/", views.annual_reports, name="annual_reports"),
    path("quarterly-results/", views.quarterly_results, name="quarterly_results"),
    path("earnings-releases/", views.earnings_releases, name="earnings_releases"),
    path("sec-filings/", views.sec_filings, name="sec_filings"),

    # Stock Information
    path("stock/", views.stock, name="stock"),
    path("stock-history/", views.stock_history, name="stock_history"),
    path("dividends/", views.dividends, name="dividends"),

    # Corporate Governance
    path("governance/", views.governance, name="governance"),
    path("board-of-directors/", views.board_of_directors, name="board_of_directors"),
    path("board-committees/", views.board_committees, name="board_committees"),
    path("corporate-policies/", views.corporate_policies, name="corporate_policies"),

    # ESG (Environmental / Social / Governance)
    path("esg/", views.esg, name="esg"),
    path("sustainability-reports/", views.sustainability_reports, name="sustainability_reports"),
    path("csr/", views.csr, name="csr"),

    # Presentations & Resources
    path("presentations/", views.presentations, name="presentations"),
    path("investor-resources/", views.investor_resources, name="investor_resources"),
    path("faq/", views.investor_faq, name="investor_faq"),

    # Investor Events
    path("events/", views.investor_events, name="investor_events"),
    path("webcasts/", views.webcasts, name="webcasts"),
    path("conference-calls/", views.conference_calls, name="conference_calls"),

    # Shareholder Services
    path("shareholder-info/", views.shareholder_info, name="shareholder_info"),
    path("transfer-agent/", views.transfer_agent, name="transfer_agent"),
    path("shareholder-contacts/", views.shareholder_contacts, name="shareholder_contacts"),
]
