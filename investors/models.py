from django.db import models


# ============================================
# STOCK INFORMATION
# ============================================
class StockInfo(models.Model):
    """Singleton model for current stock data"""
    ticker_symbol = models.CharField(max_length=20, default="NXT")
    exchange = models.CharField(max_length=50, default="NYSE")
    current_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price_change = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    price_change_percent = models.DecimalField(max_digits=5, decimal_places=2, default=0)
    
    # 52 Week Data
    week_52_high = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    week_52_low = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    
    # Market Data
    market_cap = models.CharField(max_length=50, blank=True)
    volume = models.CharField(max_length=50, blank=True)
    avg_volume = models.CharField(max_length=50, blank=True)
    pe_ratio = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    eps = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    # Key Metrics
    annual_revenue = models.CharField(max_length=50, blank=True)
    revenue_growth = models.CharField(max_length=20, blank=True)
    net_income = models.CharField(max_length=50, blank=True)
    income_growth = models.CharField(max_length=20, blank=True)
    enterprise_clients = models.CharField(max_length=50, blank=True)
    
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Stock Info"
        verbose_name_plural = "Stock Info"
    
    def __str__(self):
        return f"{self.exchange}: {self.ticker_symbol}"
    
    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


# ============================================
# FINANCIAL REPORTS
# ============================================
class FinancialReport(models.Model):
    """Annual and quarterly financial reports"""
    REPORT_TYPE_CHOICES = [
        ('annual', 'Annual Report'),
        ('quarterly', 'Quarterly Report'),
    ]
    
    title = models.CharField(max_length=300)
    report_type = models.CharField(max_length=20, choices=REPORT_TYPE_CHOICES)
    fiscal_year = models.IntegerField()
    fiscal_quarter = models.CharField(max_length=10, blank=True, help_text="Q1, Q2, Q3, Q4")
    
    # Financial Highlights
    revenue = models.CharField(max_length=50, blank=True)
    revenue_growth = models.CharField(max_length=20, blank=True)
    net_income = models.CharField(max_length=50, blank=True)
    income_growth = models.CharField(max_length=20, blank=True)
    eps = models.CharField(max_length=20, blank=True)
    eps_growth = models.CharField(max_length=20, blank=True)
    free_cash_flow = models.CharField(max_length=50, blank=True)
    fcf_growth = models.CharField(max_length=20, blank=True)
    
    summary = models.TextField(blank=True)
    report_file = models.FileField(upload_to='investors/reports/', blank=True, null=True)
    published_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-fiscal_year', '-fiscal_quarter', '-published_date']
    
    def __str__(self):
        return self.title


class EarningsRelease(models.Model):
    """Earnings press releases"""
    title = models.CharField(max_length=300)
    fiscal_year = models.IntegerField()
    fiscal_quarter = models.CharField(max_length=10)
    
    headline = models.CharField(max_length=500, blank=True)
    summary = models.TextField(blank=True)
    content = models.TextField(blank=True)
    
    # Key Highlights
    revenue = models.CharField(max_length=50, blank=True)
    net_income = models.CharField(max_length=50, blank=True)
    eps = models.CharField(max_length=20, blank=True)
    
    pdf_file = models.FileField(upload_to='investors/earnings/', blank=True, null=True)
    published_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title


class SECFiling(models.Model):
    """SEC regulatory filings"""
    FILING_TYPE_CHOICES = [
        ('10-K', '10-K (Annual Report)'),
        ('10-Q', '10-Q (Quarterly Report)'),
        ('8-K', '8-K (Current Report)'),
        ('DEF 14A', 'DEF 14A (Proxy Statement)'),
        ('S-1', 'S-1 (Registration)'),
        ('4', 'Form 4 (Insider Trading)'),
        ('other', 'Other'),
    ]
    
    filing_type = models.CharField(max_length=20, choices=FILING_TYPE_CHOICES)
    title = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    filing_date = models.DateField()
    
    filing_file = models.FileField(upload_to='investors/sec/', blank=True, null=True)
    external_url = models.URLField(blank=True, help_text="Link to SEC EDGAR")
    
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-filing_date']
        verbose_name = "SEC Filing"
        verbose_name_plural = "SEC Filings"
    
    def __str__(self):
        return f"{self.filing_type} - {self.title}"


# ============================================
# DIVIDENDS
# ============================================
class Dividend(models.Model):
    """Dividend history"""
    year = models.IntegerField()
    quarter = models.CharField(max_length=10, blank=True)
    
    amount_per_share = models.DecimalField(max_digits=10, decimal_places=4)
    declaration_date = models.DateField()
    record_date = models.DateField()
    payment_date = models.DateField()
    
    dividend_type = models.CharField(max_length=50, default="Regular", blank=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-payment_date']
    
    def __str__(self):
        return f"{self.year} {self.quarter} - ${self.amount_per_share}"


# ============================================
# CORPORATE GOVERNANCE
# ============================================
class BoardDirector(models.Model):
    """Board of Directors members"""
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    bio = models.TextField()
    
    photo = models.ImageField(upload_to='investors/directors/', blank=True, null=True)
    
    joined_date = models.DateField(null=True, blank=True)
    is_independent = models.BooleanField(default=True)
    is_chair = models.BooleanField(default=False)
    
    committees = models.CharField(max_length=300, blank=True, help_text="Comma-separated committee names")
    linkedin_url = models.URLField(blank=True)
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name = "Board Director"
        verbose_name_plural = "Board Directors"
    
    def __str__(self):
        return f"{self.name} - {self.title}"


class BoardCommittee(models.Model):
    """Board committees"""
    name = models.CharField(max_length=200)
    description = models.TextField()
    
    chair = models.ForeignKey(BoardDirector, on_delete=models.SET_NULL, null=True, blank=True, related_name='committees_chaired')
    members = models.ManyToManyField(BoardDirector, blank=True, related_name='committee_memberships')
    
    charter_file = models.FileField(upload_to='investors/committees/', blank=True, null=True)
    icon = models.CharField(max_length=50, default="clipboard")
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.name


class CorporatePolicy(models.Model):
    """Corporate governance policies and documents"""
    POLICY_TYPE_CHOICES = [
        ('governance', 'Governance Guidelines'),
        ('ethics', 'Code of Ethics'),
        ('bylaws', 'Corporate Bylaws'),
        ('charter', 'Committee Charter'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    policy_type = models.CharField(max_length=50, choices=POLICY_TYPE_CHOICES, default='governance')
    description = models.TextField(blank=True)
    content = models.TextField(blank=True)
    
    document_file = models.FileField(upload_to='investors/policies/', blank=True, null=True)
    last_updated = models.DateField(null=True, blank=True)
    
    icon = models.CharField(max_length=50, default="document")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Corporate Policy"
        verbose_name_plural = "Corporate Policies"
    
    def __str__(self):
        return self.title


# ============================================
# ESG (Environmental, Social, Governance)
# ============================================
class ESGReport(models.Model):
    """ESG and Sustainability reports"""
    REPORT_TYPE_CHOICES = [
        ('sustainability', 'Sustainability Report'),
        ('csr', 'CSR Report'),
        ('esg', 'ESG Report'),
        ('environmental', 'Environmental Report'),
        ('diversity', 'Diversity Report'),
    ]
    
    title = models.CharField(max_length=300)
    report_type = models.CharField(max_length=50, choices=REPORT_TYPE_CHOICES)
    year = models.IntegerField()
    
    summary = models.TextField(blank=True)
    highlights = models.TextField(blank=True, help_text="Key highlights, one per line")
    
    report_file = models.FileField(upload_to='investors/esg/', blank=True, null=True)
    cover_image = models.ImageField(upload_to='investors/esg/covers/', blank=True, null=True)
    
    published_date = models.DateField()
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-year', '-published_date']
        verbose_name = "ESG Report"
        verbose_name_plural = "ESG Reports"
    
    def __str__(self):
        return self.title


class CSRInitiative(models.Model):
    """Corporate Social Responsibility initiatives"""
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=100, blank=True, help_text="e.g., Environment, Community, Education")
    description = models.TextField()
    
    impact_metric = models.CharField(max_length=200, blank=True, help_text="e.g., '10,000 trees planted'")
    icon = models.CharField(max_length=50, default="globe")
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "CSR Initiative"
        verbose_name_plural = "CSR Initiatives"
    
    def __str__(self):
        return self.title


# ============================================
# PRESENTATIONS & RESOURCES
# ============================================
class InvestorPresentation(models.Model):
    """Investor presentations and slide decks"""
    PRESENTATION_TYPE_CHOICES = [
        ('earnings', 'Earnings Call'),
        ('conference', 'Industry Conference'),
        ('investor_day', 'Investor Day'),
        ('overview', 'Company Overview'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=300)
    presentation_type = models.CharField(max_length=50, choices=PRESENTATION_TYPE_CHOICES)
    event_name = models.CharField(max_length=200, blank=True)
    
    description = models.TextField(blank=True)
    presentation_date = models.DateField()
    
    file = models.FileField(upload_to='investors/presentations/', blank=True, null=True)
    thumbnail = models.ImageField(upload_to='investors/presentations/thumbs/', blank=True, null=True)
    
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-presentation_date']
    
    def __str__(self):
        return self.title


# ============================================
# INVESTOR EVENTS
# ============================================
class InvestorEvent(models.Model):
    """Webcasts, conference calls, and investor events"""
    EVENT_TYPE_CHOICES = [
        ('earnings_call', 'Earnings Call'),
        ('webcast', 'Webcast'),
        ('conference', 'Conference'),
        ('investor_day', 'Investor Day'),
        ('annual_meeting', 'Annual Meeting'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=300)
    event_type = models.CharField(max_length=50, choices=EVENT_TYPE_CHOICES)
    
    description = models.TextField(blank=True)
    event_date = models.DateTimeField()
    end_date = models.DateTimeField(null=True, blank=True)
    
    location = models.CharField(max_length=200, blank=True)
    is_virtual = models.BooleanField(default=True)
    
    # Links
    registration_url = models.URLField(blank=True)
    webcast_url = models.URLField(blank=True)
    replay_url = models.URLField(blank=True)
    
    # Call-in details
    dial_in_us = models.CharField(max_length=50, blank=True)
    dial_in_intl = models.CharField(max_length=50, blank=True)
    passcode = models.CharField(max_length=50, blank=True)
    
    is_upcoming = models.BooleanField(default=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-event_date']
    
    def __str__(self):
        return self.title


# ============================================
# INVESTOR FAQ
# ============================================
class InvestorFAQ(models.Model):
    """Investor frequently asked questions"""
    CATEGORY_CHOICES = [
        ('general', 'General'),
        ('stock', 'Stock & Dividends'),
        ('financials', 'Financial Information'),
        ('governance', 'Governance'),
        ('contact', 'Contact Information'),
    ]
    
    question = models.CharField(max_length=500)
    answer = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='general')
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['category', 'order']
        verbose_name = "Investor FAQ"
        verbose_name_plural = "Investor FAQs"
    
    def __str__(self):
        return self.question[:50]


# ============================================
# SHAREHOLDER SERVICES
# ============================================
class TransferAgentInfo(models.Model):
    """Transfer agent information - singleton"""
    company_name = models.CharField(max_length=200)
    address = models.TextField()
    phone = models.CharField(max_length=50, blank=True)
    toll_free = models.CharField(max_length=50, blank=True)
    fax = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    
    services_description = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Transfer Agent Info"
        verbose_name_plural = "Transfer Agent Info"
    
    def __str__(self):
        return self.company_name
    
    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


class ShareholderContact(models.Model):
    """Investor relations contact information"""
    CONTACT_TYPE_CHOICES = [
        ('ir', 'Investor Relations'),
        ('media', 'Media Inquiries'),
        ('general', 'General Inquiries'),
    ]
    
    name = models.CharField(max_length=200, blank=True)
    title = models.CharField(max_length=200, blank=True)
    contact_type = models.CharField(max_length=50, choices=CONTACT_TYPE_CHOICES, default='ir')
    
    email = models.EmailField()
    phone = models.CharField(max_length=50, blank=True)
    
    address = models.TextField(blank=True)
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.contact_type} - {self.email}"
