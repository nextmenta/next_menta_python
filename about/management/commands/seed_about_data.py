"""
Management command to seed the About app with sample data.
Usage: python manage.py seed_about_data
"""

from django.core.management.base import BaseCommand
from about.models import (
    CompanyInfo, CoreValue, TeamMember, BoardCommittee, Milestone, Award,
    Location, Partner, CorporateResponsibilityArea, CSRInitiative,
    CultureValue, DiversityMetric, EmployeeBenefit, EthicsPolicy,
    NewsCategory, NewsArticle, PressResource, CareerBenefit, 
    LearningProgram, ExpertiseArea, LeadershipCategory
)


class Command(BaseCommand):
    help = 'Seeds the About app with sample data'

    def handle(self, *args, **options):
        self.stdout.write('Seeding About app data...')

        # Create Company Info
        company, created = CompanyInfo.objects.update_or_create(
            id=1,
            defaults={
                'name': 'NextMenta',
                'tagline': 'A global technology company dedicated to helping enterprises navigate digital transformation and achieve sustainable growth.',
                'mission': 'To empower enterprises worldwide with innovative technology solutions that drive digital transformation, enhance operational efficiency, and create sustainable competitive advantages.',
                'vision': 'To be the world\'s most trusted partner for digital innovation, recognized for excellence in technology solutions, exceptional client relationships, and positive global impact.',
                'description': 'NextMenta is a leading global technology consulting and digital services company. We partner with enterprises worldwide to help them reimagine their businesses, build innovative solutions, and drive meaningful transformation.',
                'founded_year': 2009,
                'employees_count': '1000+',
                'clients_count': '500+',
                'countries_count': '50+',
                'years_experience': '15+',
            }
        )
        self.stdout.write(f'  {"Created" if created else "Updated"} CompanyInfo')

        # Create Core Values
        core_values_data = [
            {'title': 'Integrity', 'description': 'We uphold the highest standards of integrity in all our actions and decisions.', 'icon': 'shield', 'order': 1},
            {'title': 'Innovation', 'description': 'We continuously push boundaries and embrace new ideas to deliver cutting-edge solutions.', 'icon': 'lightning', 'order': 2},
            {'title': 'Collaboration', 'description': 'We work together as one team, leveraging diverse perspectives to achieve excellence.', 'icon': 'users', 'order': 3},
            {'title': 'Client Focus', 'description': 'We put our clients first, understanding their needs and exceeding their expectations.', 'icon': 'heart', 'order': 4},
        ]
        for value_data in core_values_data:
            obj, created = CoreValue.objects.update_or_create(
                title=value_data['title'],
                defaults=value_data
            )
        self.stdout.write(f'  Created {len(core_values_data)} Core Values')

        # Create Leadership Categories
        categories_data = [
            {'name': 'Executive Leadership', 'order': 1},
            {'name': 'Board of Directors', 'order': 2},
            {'name': 'Regional Leadership', 'order': 3},
        ]
        categories = {}
        for cat_data in categories_data:
            obj, created = LeadershipCategory.objects.update_or_create(
                name=cat_data['name'],
                defaults=cat_data
            )
            # Use simple key for lookup
            key = cat_data['name'].lower().split()[0]  # 'executive', 'board', 'regional'
            categories[key] = obj
        self.stdout.write(f'  Created {len(categories_data)} Leadership Categories')

        # Create Team Members (Executives)
        executives_data = [
            {'name': 'Michael Chen', 'title': 'Chief Executive Officer', 'bio': '20+ years in technology leadership. Former CTO at Fortune 100 company. Passionate about digital transformation.', 'order': 1, 'category': 'executive'},
            {'name': 'Sarah Williams', 'title': 'Chief Technology Officer', 'bio': 'AI/ML expert with 15+ years experience. Led innovation labs at major tech companies. PhD in Computer Science.', 'order': 2, 'category': 'executive'},
            {'name': 'David Rodriguez', 'title': 'Chief Operating Officer', 'bio': 'Operations expert with global delivery experience. Former partner at leading consulting firm. MBA from Harvard.', 'order': 3, 'category': 'executive'},
            {'name': 'Jennifer Park', 'title': 'Chief Financial Officer', 'bio': 'CPA with 18+ years in corporate finance. Expertise in M&A and strategic investments. Former CFO at tech unicorn.', 'order': 4, 'category': 'executive'},
            {'name': 'Amanda Foster', 'title': 'Chief Marketing Officer', 'bio': 'Brand strategist with 15+ years experience. Led marketing at global tech brands. Expert in digital marketing.', 'order': 5, 'category': 'executive'},
            {'name': 'Robert Thompson', 'title': 'Chief Human Resources Officer', 'bio': 'HR leader with 20+ years experience. Champion of diversity and inclusion. Expert in talent development.', 'order': 6, 'category': 'executive'},
        ]
        for exec_data in executives_data:
            obj, created = TeamMember.objects.update_or_create(
                name=exec_data['name'],
                defaults=exec_data
            )
        self.stdout.write(f'  Created {len(executives_data)} Executive Team Members')

        # Create Board Members
        board_data = [
            {'name': 'Dr. Elizabeth Warren', 'title': 'Board Chair', 'bio': 'Former CEO of Global Tech Corp. 30+ years of technology industry experience.', 'order': 1, 'category': 'board'},
            {'name': 'James Morrison', 'title': 'Lead Independent Director', 'bio': 'Former CFO of Fortune 500 companies. Expert in corporate governance and finance.', 'order': 2, 'category': 'board'},
            {'name': 'Dr. Aisha Patel', 'title': 'Director', 'bio': 'Professor of Computer Science at MIT. Leading researcher in AI and machine learning.', 'order': 3, 'category': 'board'},
        ]
        for board_member_data in board_data:
            obj, created = TeamMember.objects.update_or_create(
                name=board_member_data['name'],
                defaults=board_member_data
            )
        self.stdout.write(f'  Created {len(board_data)} Board Members')

        # Create Regional Leaders
        regional_data = [
            {'name': 'James Miller', 'title': 'President, Americas', 'location': 'New York, USA', 'order': 1, 'category': 'regional'},
            {'name': 'Emma Schmidt', 'title': 'President, Europe', 'location': 'London, UK', 'order': 2, 'category': 'regional'},
            {'name': 'Kenji Tanaka', 'title': 'President, Asia-Pacific', 'location': 'Singapore', 'order': 3, 'category': 'regional'},
            {'name': 'Fatima Al-Hassan', 'title': 'President, Middle East & Africa', 'location': 'Dubai, UAE', 'order': 4, 'category': 'regional'},
        ]
        for regional_data_item in regional_data:
            obj, created = TeamMember.objects.update_or_create(
                name=regional_data_item['name'],
                defaults=regional_data_item
            )
        self.stdout.write(f'  Created {len(regional_data)} Regional Leaders')

        # Create Milestones
        milestones_data = [
            {'year': 2009, 'title': 'NextMenta Founded', 'description': 'NextMenta was founded by five visionary technologists in a small office. Our initial focus was on custom software development and IT consulting for local businesses.', 'is_major': True},
            {'year': 2011, 'title': 'Team Expands to 50', 'description': 'Rapid growth sees our team expand to 50 employees. We open our first dedicated development center and begin building specialized practice areas.', 'is_major': False},
            {'year': 2012, 'title': 'First Fortune 500 Client', 'description': 'Landing our first Fortune 500 client marks a significant milestone. This partnership validates our capabilities and opens doors to enterprise-level engagements.', 'is_major': True},
            {'year': 2014, 'title': 'First International Office', 'description': 'We open our first international office in London, marking the beginning of our global expansion strategy and serving European clients.', 'is_major': True},
            {'year': 2015, 'title': 'Global Expansion', 'description': 'Major expansion into Asia-Pacific with offices in Singapore and Sydney. Our global footprint now spans 20+ countries with 200+ employees.', 'is_major': False},
            {'year': 2017, 'title': 'Digital Transformation Practice', 'description': 'Launch of our dedicated Digital Transformation practice, helping enterprises reimagine their businesses for the digital age.', 'is_major': False},
            {'year': 2018, 'title': 'AI & Cloud Excellence', 'description': 'Establishment of AI/ML and Cloud Centers of Excellence. Strategic partnerships formed with major cloud providers including AWS, Azure, and Google Cloud.', 'is_major': True},
            {'year': 2020, 'title': '500+ Clients Milestone', 'description': 'Despite global challenges, we reach a landmark of 500+ clients across 50+ countries. Remote work transformation accelerates our digital-first approach.', 'is_major': True},
            {'year': 2022, 'title': '1000+ Team Members', 'description': 'Our global team grows to over 1,000 professionals. We launch NextMenta Academy for continuous learning and talent development.', 'is_major': True},
            {'year': 2024, 'title': 'Generative AI Leadership', 'description': 'Launch of our Generative AI practice, helping clients harness the power of large language models and AI-driven innovation.', 'is_major': True},
            {'year': 2025, 'title': 'The Future is Now', 'description': 'Continuing to innovate and expand, we\'re focused on emerging technologies including quantum computing, edge computing, and sustainable technology solutions.', 'is_major': False},
        ]
        for milestone_data in milestones_data:
            obj, created = Milestone.objects.update_or_create(
                year=milestone_data['year'],
                title=milestone_data['title'],
                defaults=milestone_data
            )
        self.stdout.write(f'  Created {len(milestones_data)} Milestones')

        # Create Awards
        awards_data = [
            {'title': 'Best Digital Transformation Partner', 'organization': 'Tech Excellence Awards', 'year': 2024, 'description': 'Recognized for outstanding client outcomes in digital transformation projects.'},
            {'title': 'Top 100 IT Services Companies', 'organization': 'Global IT Magazine', 'year': 2024, 'description': 'Ranked among the world\'s leading IT services providers.'},
            {'title': 'Cloud Partner of the Year', 'organization': 'AWS', 'year': 2023, 'description': 'Awarded for exceptional cloud migration and modernization services.'},
            {'title': 'Best Workplace in Technology', 'organization': 'Great Place to Work', 'year': 2023, 'description': 'Recognized for outstanding employee experience and culture.'},
        ]
        for award_data in awards_data:
            obj, created = Award.objects.update_or_create(
                title=award_data['title'],
                year=award_data['year'],
                defaults=award_data
            )
        self.stdout.write(f'  Created {len(awards_data)} Awards')

        # Create Locations
        locations_data = [
            {'name': 'Global Headquarters', 'city': 'New York', 'country': 'United States', 'location_type': 'headquarters', 'address': '123 Innovation Avenue, New York, NY 10001'},
            {'name': 'London Office', 'city': 'London', 'country': 'United Kingdom', 'location_type': 'regional', 'address': '456 Tech Street, London EC2A 1AB'},
            {'name': 'Singapore Hub', 'city': 'Singapore', 'country': 'Singapore', 'location_type': 'regional', 'address': '789 Digital Plaza, Singapore 018956'},
            {'name': 'India Delivery Center', 'city': 'Bangalore', 'country': 'India', 'location_type': 'delivery', 'address': 'Tech Park, Bangalore 560001'},
        ]
        for location_data in locations_data:
            obj, created = Location.objects.update_or_create(
                name=location_data['name'],
                defaults=location_data
            )
        self.stdout.write(f'  Created {len(locations_data)} Locations')

        # Create Partners
        partners_data = [
            {'name': 'Amazon Web Services', 'partner_type': 'cloud', 'description': 'Premier Consulting Partner for AWS cloud services.'},
            {'name': 'Microsoft Azure', 'partner_type': 'cloud', 'description': 'Gold Partner for Azure cloud solutions and services.'},
            {'name': 'Google Cloud', 'partner_type': 'cloud', 'description': 'Premier Partner for Google Cloud Platform services.'},
            {'name': 'Salesforce', 'partner_type': 'technology', 'description': 'Platinum Partner for Salesforce CRM implementations.'},
            {'name': 'SAP', 'partner_type': 'technology', 'description': 'Gold Partner for SAP enterprise solutions.'},
        ]
        for partner_data in partners_data:
            obj, created = Partner.objects.update_or_create(
                name=partner_data['name'],
                defaults=partner_data
            )
        self.stdout.write(f'  Created {len(partners_data)} Partners')

        # Create Expertise Areas
        expertise_data = [
            {'title': 'Cloud Computing', 'icon': 'cloud', 'order': 1},
            {'title': 'AI & ML', 'icon': 'cpu', 'order': 2},
            {'title': 'Mobile Apps', 'icon': 'mobile', 'order': 3},
            {'title': 'Data Analytics', 'icon': 'chart', 'order': 4},
            {'title': 'Cybersecurity', 'icon': 'lock', 'order': 5},
            {'title': 'DevOps', 'icon': 'code', 'order': 6},
        ]
        for expertise in expertise_data:
            obj, created = ExpertiseArea.objects.update_or_create(
                title=expertise['title'],
                defaults=expertise
            )
        self.stdout.write(f'  Created {len(expertise_data)} Expertise Areas')

        # Create Culture Values
        culture_data = [
            {'title': 'Work-Life Balance', 'description': 'We believe in sustainable work practices that allow our team members to thrive both professionally and personally.', 'order': 1},
            {'title': 'Continuous Learning', 'description': 'We invest in our people\'s growth with training programs, certifications, and learning opportunities.', 'order': 2},
            {'title': 'Inclusive Environment', 'description': 'We celebrate diversity and create an environment where everyone feels welcomed and valued.', 'order': 3},
        ]
        for culture in culture_data:
            obj, created = CultureValue.objects.update_or_create(
                title=culture['title'],
                defaults=culture
            )
        self.stdout.write(f'  Created {len(culture_data)} Culture Values')

        # Create Employee Benefits
        benefits_data = [
            {'title': 'Health Insurance', 'description': 'Comprehensive medical, dental, and vision coverage for you and your family.', 'icon': 'health', 'order': 1},
            {'title': 'Remote Work', 'description': 'Flexible work arrangements with hybrid and remote options available.', 'icon': 'home', 'order': 2},
            {'title': 'Learning Budget', 'description': 'Annual learning allowance for courses, certifications, and conferences.', 'icon': 'book', 'order': 3},
            {'title': 'Wellness Programs', 'description': 'Mental health support, gym memberships, and wellness initiatives.', 'icon': 'heart', 'order': 4},
        ]
        for benefit in benefits_data:
            obj, created = EmployeeBenefit.objects.update_or_create(
                title=benefit['title'],
                defaults=benefit
            )
        self.stdout.write(f'  Created {len(benefits_data)} Employee Benefits')

        # Create CSR Areas and Initiatives
        csr_areas = [
            {'title': 'Environmental Sustainability', 'description': 'Committed to reducing our environmental footprint.', 'order': 1},
            {'title': 'Community Development', 'description': 'Supporting local communities through technology and education.', 'order': 2},
            {'title': 'Digital Inclusion', 'description': 'Bridging the digital divide through technology access programs.', 'order': 3},
        ]
        for area_data in csr_areas:
            area, created = CorporateResponsibilityArea.objects.update_or_create(
                title=area_data['title'],
                defaults=area_data
            )
        self.stdout.write(f'  Created {len(csr_areas)} CSR Areas')

        self.stdout.write(self.style.SUCCESS('Successfully seeded About app data!'))
