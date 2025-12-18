from django.shortcuts import render

# Investors Home
def investors_home(request):
    return render(request, 'investors/investors_home.html')

# Financial Reporting
def financials(request):
    return render(request, 'investors/financials.html')

def annual_reports(request):
    return render(request, 'investors/annual_reports.html')

def quarterly_results(request):
    return render(request, 'investors/quarterly_results.html')

def earnings_releases(request):
    return render(request, 'investors/earnings_releases.html')

def sec_filings(request):
    return render(request, 'investors/sec_filings.html')

# Stock Information
def stock(request):
    return render(request, 'investors/stock.html')

def stock_history(request):
    return render(request, 'investors/stock_history.html')

def dividends(request):
    return render(request, 'investors/dividends.html')

# Corporate Governance
def governance(request):
    return render(request, 'investors/governance.html')

def board_of_directors(request):
    return render(request, 'investors/board_of_directors.html')

def board_committees(request):
    return render(request, 'investors/board_committees.html')

def corporate_policies(request):
    return render(request, 'investors/corporate_policies.html')

# ESG
def esg(request):
    return render(request, 'investors/esg.html')

def sustainability_reports(request):
    return render(request, 'investors/sustainability_reports.html')

def csr(request):
    return render(request, 'investors/csr.html')

# Presentations & Resources
def presentations(request):
    return render(request, 'investors/presentations.html')

def investor_resources(request):
    return render(request, 'investors/investor_resources.html')

def investor_faq(request):
    return render(request, 'investors/investor_faq.html')

# Investor Events
def investor_events(request):
    return render(request, 'investors/investor_events.html')

def webcasts(request):
    return render(request, 'investors/webcasts.html')

def conference_calls(request):
    return render(request, 'investors/conference_calls.html')

# Shareholder Services
def shareholder_info(request):
    return render(request, 'investors/shareholder_info.html')

def transfer_agent(request):
    return render(request, 'investors/transfer_agent.html')

def shareholder_contacts(request):
    return render(request, 'investors/shareholder_contacts.html')
