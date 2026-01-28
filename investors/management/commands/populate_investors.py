from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta
from investors.models import (
    StockInfo, FinancialReport, EarningsRelease, SECFiling, Dividend,
    BoardDirector, BoardCommittee, CorporatePolicy,
    ESGReport, CSRInitiative, InvestorPresentation, InvestorEvent,
    InvestorFAQ, TransferAgentInfo, ShareholderContact
)


class Command(BaseCommand):
    help = 'Populate the investors app with dummy data'

    def handle(self, *args, **options):
        self.stdout.write('Creating dummy data for Investors app...')

        # Stock Info (Singleton)
        stock, _ = StockInfo.objects.update_or_create(
            pk=1,
            defaults={
                'ticker_symbol': 'NMTA',
                'exchange': 'NASDAQ',
                'current_price': 187.42,
                'price_change': 3.28,
                'price_change_percent': 1.78,
                'week_52_high': 212.50,
                'week_52_low': 142.30,
                'market_cap': '$48.2B',
                'volume': '2.4M',
                'avg_volume': '3.1M',
                'pe_ratio': 32.5,
                'eps': 5.77,
                'annual_revenue': '$12.8B',
                'revenue_growth': '+24%',
                'net_income': '$2.1B',
                'income_growth': '+31%',
                'enterprise_clients': '2,500+',
            }
        )
        self.stdout.write(self.style.SUCCESS('✓ Created StockInfo'))

        # Financial Reports
        reports_data = [
            {'title': 'Annual Report 2025', 'report_type': 'annual', 'fiscal_year': 2025, 'fiscal_quarter': 'FY', 'revenue': '$12.8B', 'net_income': '$2.1B', 'eps': '$5.77', 'revenue_growth': '+24%', 'summary': 'Record-breaking year with significant growth across all business segments.'},
            {'title': 'Annual Report 2024', 'report_type': 'annual', 'fiscal_year': 2024, 'fiscal_quarter': 'FY', 'revenue': '$10.3B', 'net_income': '$1.6B', 'eps': '$4.42', 'revenue_growth': '+19%', 'summary': 'Strong performance driven by enterprise digital transformation projects.'},
            {'title': 'Annual Report 2023', 'report_type': 'annual', 'fiscal_year': 2023, 'fiscal_quarter': 'FY', 'revenue': '$8.7B', 'net_income': '$1.2B', 'eps': '$3.31', 'revenue_growth': '+15%', 'summary': 'Continued expansion into new markets and verticals.'},
            {'title': 'Q4 2025 Report', 'report_type': 'quarterly', 'fiscal_year': 2025, 'fiscal_quarter': 'Q4', 'revenue': '$3.8B', 'net_income': '$620M', 'eps': '$1.71', 'revenue_growth': '+22%'},
            {'title': 'Q3 2025 Report', 'report_type': 'quarterly', 'fiscal_year': 2025, 'fiscal_quarter': 'Q3', 'revenue': '$3.5B', 'net_income': '$580M', 'eps': '$1.59', 'revenue_growth': '+25%'},
            {'title': 'Q2 2025 Report', 'report_type': 'quarterly', 'fiscal_year': 2025, 'fiscal_quarter': 'Q2', 'revenue': '$3.2B', 'net_income': '$520M', 'eps': '$1.43', 'revenue_growth': '+23%'},
            {'title': 'Q1 2025 Report', 'report_type': 'quarterly', 'fiscal_year': 2025, 'fiscal_quarter': 'Q1', 'revenue': '$2.9B', 'net_income': '$480M', 'eps': '$1.32', 'revenue_growth': '+21%'},
        ]
        for i, data in enumerate(reports_data):
            FinancialReport.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'published_date': timezone.now() - timedelta(days=i*30)}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Financial Reports'))

        # Earnings Releases
        earnings_data = [
            {'title': 'NextMenta Reports Q4 2025 Results', 'fiscal_year': 2025, 'fiscal_quarter': 'Q4', 'headline': 'Revenue up 22% year-over-year, exceeds analyst expectations', 'revenue': '$3.8B', 'net_income': '$620M', 'eps': '$1.71'},
            {'title': 'NextMenta Reports Q3 2025 Results', 'fiscal_year': 2025, 'fiscal_quarter': 'Q3', 'headline': 'Strong enterprise demand drives 25% revenue growth', 'revenue': '$3.5B', 'net_income': '$580M', 'eps': '$1.59'},
            {'title': 'NextMenta Reports Q2 2025 Results', 'fiscal_year': 2025, 'fiscal_quarter': 'Q2', 'headline': 'Continued momentum in cloud and AI solutions', 'revenue': '$3.2B', 'net_income': '$520M', 'eps': '$1.43'},
            {'title': 'NextMenta Reports Q1 2025 Results', 'fiscal_year': 2025, 'fiscal_quarter': 'Q1', 'headline': 'Solid start to fiscal year with 21% revenue growth', 'revenue': '$2.9B', 'net_income': '$480M', 'eps': '$1.32'},
        ]
        for i, data in enumerate(earnings_data):
            EarningsRelease.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'published_date': timezone.now() - timedelta(days=i*90)}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Earnings Releases'))

        # SEC Filings
        sec_data = [
            {'filing_type': '10-K', 'title': 'Annual Report for Fiscal Year 2025', 'description': 'Comprehensive annual report including audited financial statements.'},
            {'filing_type': '10-Q', 'title': 'Quarterly Report Q3 2025', 'description': 'Quarterly financial report for the period ending September 30, 2025.'},
            {'filing_type': '8-K', 'title': 'Current Report - Leadership Transition', 'description': 'Announcement of new Chief Technology Officer appointment.'},
            {'filing_type': 'DEF 14A', 'title': 'Proxy Statement 2025', 'description': 'Proxy statement for the 2025 Annual Meeting of Shareholders.'},
            {'filing_type': '10-Q', 'title': 'Quarterly Report Q2 2025', 'description': 'Quarterly financial report for the period ending June 30, 2025.'},
            {'filing_type': '8-K', 'title': 'Current Report - Strategic Acquisition', 'description': 'Announcement of acquisition of CloudScale Technologies.'},
        ]
        for i, data in enumerate(sec_data):
            SECFiling.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'filing_date': timezone.now() - timedelta(days=i*15)}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created SEC Filings'))

        # Dividends
        dividends_data = [
            {'year': 2025, 'quarter': 'Q4', 'amount_per_share': 0.42, 'dividend_type': 'Quarterly'},
            {'year': 2025, 'quarter': 'Q3', 'amount_per_share': 0.42, 'dividend_type': 'Quarterly'},
            {'year': 2025, 'quarter': 'Q2', 'amount_per_share': 0.40, 'dividend_type': 'Quarterly'},
            {'year': 2025, 'quarter': 'Q1', 'amount_per_share': 0.40, 'dividend_type': 'Quarterly'},
            {'year': 2024, 'quarter': 'Q4', 'amount_per_share': 0.38, 'dividend_type': 'Quarterly'},
            {'year': 2024, 'quarter': 'Q3', 'amount_per_share': 0.38, 'dividend_type': 'Quarterly'},
        ]
        for i, data in enumerate(dividends_data):
            Dividend.objects.update_or_create(
                year=data['year'], quarter=data['quarter'],
                defaults={
                    **data,
                    'declaration_date': timezone.now() - timedelta(days=i*90+30),
                    'record_date': timezone.now() - timedelta(days=i*90+15),
                    'payment_date': timezone.now() - timedelta(days=i*90),
                }
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Dividends'))

        # Board Directors
        directors_data = [
            {'name': 'Sarah Chen', 'title': 'Chairperson & CEO', 'bio': 'Sarah Chen has led NextMenta since 2018, driving the company\'s transformation into a global technology leader. Prior to NextMenta, she served as COO at TechVentures Inc.', 'is_chair': True, 'is_independent': False, 'committees': 'Executive Committee'},
            {'name': 'Michael Rodriguez', 'title': 'Lead Independent Director', 'bio': 'Michael brings 30+ years of experience in technology and finance. He previously served as CEO of DataSystems Corp and currently sits on multiple Fortune 500 boards.', 'is_chair': False, 'is_independent': True, 'committees': 'Audit, Compensation'},
            {'name': 'Dr. Amanda Foster', 'title': 'Independent Director', 'bio': 'Dr. Foster is a distinguished professor of Computer Science at MIT and a renowned expert in artificial intelligence and machine learning.', 'is_chair': False, 'is_independent': True, 'committees': 'Technology, Nominating'},
            {'name': 'James Blackwood', 'title': 'Independent Director', 'bio': 'Former CFO of GlobalTech Industries with extensive experience in corporate finance, M&A, and capital markets.', 'is_chair': False, 'is_independent': True, 'committees': 'Audit (Chair), Risk'},
            {'name': 'Elena Vasquez', 'title': 'Independent Director', 'bio': 'Founder and former CEO of EcoInnovate, bringing expertise in sustainability and corporate responsibility to the board.', 'is_chair': False, 'is_independent': True, 'committees': 'ESG (Chair), Compensation'},
            {'name': 'David Kim', 'title': 'President & COO', 'bio': 'David Kim oversees global operations and has been instrumental in scaling NextMenta\'s international presence. He joined the company in 2015.', 'is_chair': False, 'is_independent': False, 'committees': 'Executive Committee'},
        ]
        created_directors = []
        for i, data in enumerate(directors_data):
            director, _ = BoardDirector.objects.update_or_create(
                name=data['name'],
                defaults={**data, 'order': i}
            )
            created_directors.append(director)
        self.stdout.write(self.style.SUCCESS('✓ Created Board Directors'))

        # Board Committees
        committees_data = [
            {'name': 'Audit Committee', 'description': 'Oversees financial reporting, internal controls, and the independent audit of the company\'s financial statements.'},
            {'name': 'Compensation Committee', 'description': 'Reviews and approves executive compensation, equity incentive plans, and senior management benefits.'},
            {'name': 'Nominating & Governance Committee', 'description': 'Identifies qualified board candidates and oversees corporate governance practices and policies.'},
            {'name': 'Technology Committee', 'description': 'Provides oversight of technology strategy, cybersecurity, and digital innovation initiatives.'},
            {'name': 'ESG Committee', 'description': 'Monitors environmental, social, and governance matters, including sustainability initiatives and corporate responsibility.'},
        ]
        for i, data in enumerate(committees_data):
            committee, _ = BoardCommittee.objects.update_or_create(
                name=data['name'],
                defaults={**data, 'order': i, 'chair': created_directors[min(i+1, len(created_directors)-1)]}
            )
            committee.members.set(created_directors[1:4])
        self.stdout.write(self.style.SUCCESS('✓ Created Board Committees'))

        # Corporate Policies
        policies_data = [
            {'title': 'Code of Business Conduct and Ethics', 'policy_type': 'governance', 'description': 'Standards of ethical conduct for all employees, officers, and directors.'},
            {'title': 'Corporate Governance Guidelines', 'policy_type': 'governance', 'description': 'Framework for the governance of NextMenta and its board of directors.'},
            {'title': 'Audit Committee Charter', 'policy_type': 'charter', 'description': 'Charter defining the responsibilities and authority of the Audit Committee.'},
            {'title': 'Compensation Committee Charter', 'policy_type': 'charter', 'description': 'Charter defining the responsibilities and authority of the Compensation Committee.'},
            {'title': 'Insider Trading Policy', 'policy_type': 'policy', 'description': 'Policy governing trading in company securities by insiders.'},
            {'title': 'Anti-Corruption Policy', 'policy_type': 'policy', 'description': 'Policy prohibiting bribery and corrupt practices in business dealings.'},
        ]
        for i, data in enumerate(policies_data):
            CorporatePolicy.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'order': i, 'last_updated': timezone.now() - timedelta(days=i*60)}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Corporate Policies'))

        # ESG Reports
        esg_data = [
            {'title': 'Sustainability Report 2025', 'report_type': 'sustainability', 'year': 2025, 'summary': 'Comprehensive overview of our environmental initiatives and progress toward carbon neutrality.'},
            {'title': 'ESG Impact Report 2025', 'report_type': 'esg', 'year': 2025, 'summary': 'Detailed analysis of our environmental, social, and governance performance and metrics.'},
            {'title': 'Climate Action Report 2025', 'report_type': 'climate', 'year': 2025, 'summary': 'Our climate strategy and progress toward achieving net-zero emissions by 2030.'},
            {'title': 'Corporate Social Responsibility Report 2024', 'report_type': 'csr', 'year': 2024, 'summary': 'Overview of our community engagement, philanthropy, and social impact programs.'},
            {'title': 'Sustainability Report 2024', 'report_type': 'sustainability', 'year': 2024, 'summary': 'Annual sustainability report covering environmental and social initiatives.'},
        ]
        for i, data in enumerate(esg_data):
            ESGReport.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'published_date': timezone.now() - timedelta(days=i*120)}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created ESG Reports'))

        # CSR Initiatives
        csr_data = [
            {'title': 'NextMenta STEM Education Program', 'category': 'Education', 'description': 'Partnering with schools to provide technology education and mentorship to underserved communities.', 'impact_metric': '50,000+ students reached'},
            {'title': 'Carbon Neutral Operations', 'category': 'Environment', 'description': 'Achieving carbon neutrality across all global operations through renewable energy and offsets.', 'impact_metric': '100% renewable energy'},
            {'title': 'Tech for Good Initiative', 'category': 'Community', 'description': 'Providing pro-bono technology services to non-profit organizations worldwide.', 'impact_metric': '$25M in donated services'},
            {'title': 'Diversity & Inclusion Program', 'category': 'Workplace', 'description': 'Comprehensive programs to foster a diverse and inclusive workplace culture.', 'impact_metric': '45% diverse leadership'},
            {'title': 'Digital Accessibility Initiative', 'category': 'Technology', 'description': 'Ensuring all NextMenta products meet or exceed accessibility standards.', 'impact_metric': 'WCAG 2.1 AA compliant'},
            {'title': 'Employee Volunteer Program', 'category': 'Community', 'description': 'Paid volunteer time for employees to contribute to causes they care about.', 'impact_metric': '100,000+ volunteer hours'},
        ]
        for i, data in enumerate(csr_data):
            CSRInitiative.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'order': i}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created CSR Initiatives'))

        # Investor Presentations
        presentations_data = [
            {'title': 'Q4 2025 Earnings Presentation', 'presentation_type': 'earnings', 'event_name': 'Q4 2025 Earnings Call', 'is_featured': True},
            {'title': 'Investor Day 2025 Presentation', 'presentation_type': 'investor_day', 'event_name': 'Annual Investor Day', 'is_featured': True},
            {'title': 'Goldman Sachs Technology Conference', 'presentation_type': 'conference', 'event_name': 'Goldman Sachs Conference', 'is_featured': True},
            {'title': 'Q3 2025 Earnings Presentation', 'presentation_type': 'earnings', 'event_name': 'Q3 2025 Earnings Call', 'is_featured': False},
            {'title': 'Morgan Stanley TMT Conference', 'presentation_type': 'conference', 'event_name': 'Morgan Stanley TMT Conference', 'is_featured': False},
            {'title': 'Corporate Overview - January 2025', 'presentation_type': 'corporate', 'event_name': 'Corporate Overview', 'is_featured': False},
        ]
        for i, data in enumerate(presentations_data):
            InvestorPresentation.objects.update_or_create(
                title=data['title'],
                defaults={**data, 'presentation_date': timezone.now() - timedelta(days=i*30)}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Investor Presentations'))

        # Investor Events
        events_data = [
            {'title': 'Q1 2026 Earnings Call', 'event_type': 'earnings_call', 'is_virtual': True, 'is_upcoming': True, 'description': 'Join us for our Q1 2026 earnings results and management commentary.', 'dial_in_us': '1-888-555-0123', 'dial_in_intl': '+1-212-555-0123', 'passcode': '12345'},
            {'title': 'Annual Shareholder Meeting 2026', 'event_type': 'annual_meeting', 'is_virtual': False, 'is_upcoming': True, 'description': 'Annual meeting of shareholders to vote on board elections and other proposals.', 'location': 'NextMenta Headquarters, San Francisco, CA'},
            {'title': 'Bank of America Securities Conference', 'event_type': 'conference', 'is_virtual': False, 'is_upcoming': True, 'description': 'CEO Sarah Chen will present at the BofA Securities Technology Conference.', 'location': 'New York, NY'},
            {'title': 'Q4 2025 Earnings Call', 'event_type': 'earnings_call', 'is_virtual': True, 'is_upcoming': False, 'description': 'Q4 2025 earnings results discussion.', 'replay_url': 'https://example.com/replay'},
            {'title': 'Investor Day 2025', 'event_type': 'investor_day', 'is_virtual': True, 'is_upcoming': False, 'description': 'Deep dive into company strategy and long-term vision.', 'replay_url': 'https://example.com/replay'},
        ]
        for i, data in enumerate(events_data):
            InvestorEvent.objects.update_or_create(
                title=data['title'],
                defaults={
                    **data,
                    'event_date': timezone.now() + timedelta(days=30*(2-i)) if data['is_upcoming'] else timezone.now() - timedelta(days=30*(i-2))
                }
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Investor Events'))

        # Investor FAQ
        faq_data = [
            {'question': 'When is NextMenta\'s fiscal year end?', 'answer': 'NextMenta\'s fiscal year ends on December 31st.', 'category': 'general'},
            {'question': 'Where is NextMenta stock traded?', 'answer': 'NextMenta common stock is traded on the NASDAQ Stock Market under the ticker symbol NMTA.', 'category': 'stock'},
            {'question': 'Does NextMenta pay a dividend?', 'answer': 'Yes, NextMenta pays a quarterly cash dividend. Please see our Dividends page for the current dividend amount and payment schedule.', 'category': 'stock'},
            {'question': 'How do I contact Investor Relations?', 'answer': 'You can reach our Investor Relations team by email at investors@nextmenta.com or by phone at 1-800-555-NMTA.', 'category': 'general'},
            {'question': 'Who is NextMenta\'s transfer agent?', 'answer': 'Computershare Trust Company, N.A. serves as NextMenta\'s transfer agent. See our Shareholder Services page for contact information.', 'category': 'stock'},
            {'question': 'When are earnings released?', 'answer': 'NextMenta typically releases quarterly earnings within 30 days of quarter end. Please check our Events page for the next scheduled earnings release.', 'category': 'general'},
            {'question': 'How can I receive investor materials electronically?', 'answer': 'You can sign up for email alerts on our website to receive press releases, SEC filings, and other investor materials electronically.', 'category': 'general'},
        ]
        for i, data in enumerate(faq_data):
            InvestorFAQ.objects.update_or_create(
                question=data['question'],
                defaults={**data, 'order': i}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Investor FAQs'))

        # Transfer Agent Info (Singleton)
        TransferAgentInfo.objects.update_or_create(
            pk=1,
            defaults={
                'company_name': 'Computershare Trust Company, N.A.',
                'address': 'P.O. Box 43006\nProvidence, RI 02940-3006',
                'phone': '1-781-575-2000',
                'toll_free': '1-800-736-3001',
                'email': 'web.queries@computershare.com',
                'website': 'https://www.computershare.com/investor',
                'services_description': 'Computershare provides comprehensive shareholder services including stock transfers, dividend reinvestment, and account management.'
            }
        )
        self.stdout.write(self.style.SUCCESS('✓ Created Transfer Agent Info'))

        # Shareholder Contacts
        contacts_data = [
            {'contact_type': 'ir', 'name': 'Jennifer Martinez', 'title': 'Vice President, Investor Relations', 'email': 'investors@nextmenta.com', 'phone': '1-800-555-NMTA', 'address': 'NextMenta Inc.\n100 Technology Way\nSan Francisco, CA 94105'},
            {'contact_type': 'ir', 'name': 'Robert Thompson', 'title': 'Director, Investor Relations', 'email': 'robert.thompson@nextmenta.com', 'phone': '1-415-555-0123'},
            {'contact_type': 'media', 'name': 'Communications Team', 'title': 'Corporate Communications', 'email': 'press@nextmenta.com', 'phone': '1-415-555-0124'},
            {'contact_type': 'general', 'name': 'Shareholder Services', 'title': 'Shareholder Services Team', 'email': 'shareholders@nextmenta.com', 'phone': '1-800-555-NMTA'},
        ]
        for i, data in enumerate(contacts_data):
            ShareholderContact.objects.update_or_create(
                email=data['email'],
                defaults={**data, 'order': i}
            )
        self.stdout.write(self.style.SUCCESS('✓ Created Shareholder Contacts'))

        self.stdout.write(self.style.SUCCESS('\n✅ All dummy data created successfully!'))
