import os
import random
from datetime import timedelta
from django.core.management.base import BaseCommand
from django.utils import timezone
from django.utils.text import slugify
from django.core.files.base import ContentFile
from insights.models import (
    Category, Tag, Author, Article, BlogPost, CaseStudy, Report, Whitepaper,
    Ebook, Podcast, Video, Event, Webinar, PressRelease, NewsItem
)

# Dummy text content
LOREM_IPSUM = """
Lorem ipsum dolor sit amet, consectetur adipiscing elit. Sed do eiusmod tempor incididunt ut labore et dolore magna aliqua. Ut enim ad minim veniam, quis nostrud exercitation ullamco laboris nisi ut aliquip ex ea commodo consequat. Duis aute irure dolor in reprehenderit in voluptate velit esse cillum dolore eu fugiat nulla pariatur. Excepteur sint occaecat cupidatat non proident, sunt in culpa qui officia deserunt mollit anim id est laborum.
"""

# Sample Data
CATEGORIES = [
    "Artificial Intelligence", "Cloud Computing", "Cybersecurity", "Digital Transformation",
    "Data Analytics", "Industry 4.0", "Sustainability", "FinTech", "HealthTech", "RetailTech"
]

TAGS = [
    "AI", "Machine Learning", "Big Data", "IoT", "Blockchain", "SaaS", "PaaS", 
    "DevOps", "Agile", "Zero Trust", "Privacy", "Automation", "Robotics", "5G"
]

AUTHORS = [
    {"name": "Sarah Jenkins", "title": "Chief Technology Officer", "bio": "Sarah leads our technology strategy with 15 years of experience in enterprise architecture."},
    {"name": "David Chen", "title": "Head of AI Research", "bio": "David specializes in deep learning and has published numerous papers on neural networks."},
    {"name": "Emily Rodriguez", "title": "Director of Cloud Services", "bio": "Emily helps clients navigate complex cloud migrations and optimization strategies."},
    {"name": "Michael Chang", "title": "Cybersecurity Principal", "bio": "Michael is a certified expert in ethical hacking and threat intelligence."},
    {"name": "Jessica Wright", "title": "VP of Digital Innovation", "bio": "Jessica focuses on emerging technologies and their application in business transformation."}
]

TITLES_PREFIX = [
    "The Future of", "Navigating the", "Strategies for", "Unlocking", "Mastering", 
    "Trends in", "The State of", "A Guide to", "Why You Need", "Implementing"
]

TITLES_SUFFIX = [
    "in 2026", "for Enterprise", "Success Stories", "Best Practices", "Explained",
    "Transformation", "Innovation", "Efficiency", "Growth", "Security"
]

class Command(BaseCommand):
    help = 'Populate insights app with dummy data'

    def handle(self, *args, **options):
        self.stdout.write('Deleting old data...')
        self._clear_data()
        
        self.stdout.write('Creating Categories...')
        categories = self._create_categories()
        
        self.stdout.write('Creating Tags...')
        tags = self._create_tags()
        
        self.stdout.write('Creating Authors...')
        authors = self._create_authors()
        
        self.stdout.write('Creating Articles...')
        self._create_articles(categories, tags, authors)
        
        self.stdout.write('Creating Blog Posts...')
        self._create_blog_posts(categories, tags, authors)
        
        self.stdout.write('Creating Case Studies...')
        self._create_case_studies(tags)
        
        self.stdout.write('Creating Reports...')
        self._create_reports(tags, authors)
        
        self.stdout.write('Creating Whitepapers...')
        self._create_whitepapers(authors)
        
        self.stdout.write('Creating Ebooks...')
        self._create_ebooks(authors)
        
        self.stdout.write('Creating Podcasts...')
        self._create_podcasts(tags)
        
        self.stdout.write('Creating Videos...')
        self._create_videos(tags)
        
        self.stdout.write('Creating Events & Webinars...')
        self._create_events()
        
        self.stdout.write('Creating Press Releases & News...')
        self._create_news()
        
        self.stdout.write(self.style.SUCCESS('Successfully populated insights data'))

    def _clear_data(self):
        Category.objects.all().delete()
        Tag.objects.all().delete()
        Author.objects.all().delete()
        Article.objects.all().delete()
        BlogPost.objects.all().delete()
        CaseStudy.objects.all().delete()
        Report.objects.all().delete()
        Whitepaper.objects.all().delete()
        Ebook.objects.all().delete()
        Podcast.objects.all().delete()
        Video.objects.all().delete()
        Event.objects.all().delete()
        Webinar.objects.all().delete()
        PressRelease.objects.all().delete()
        NewsItem.objects.all().delete()

    def _create_categories(self):
        saved_cats = []
        for name in CATEGORIES:
            cat = Category.objects.create(name=name, description=f"Insights related to {name}")
            saved_cats.append(cat)
        return saved_cats

    def _create_tags(self):
        saved_tags = []
        for name in TAGS:
            tag = Tag.objects.create(name=name)
            saved_tags.append(tag)
        return saved_tags

    def _create_authors(self):
        saved_authors = []
        for auth_data in AUTHORS:
            author = Author.objects.create(**auth_data)
            saved_authors.append(author)
        return saved_authors

    def _generate_content(self):
        return "\n\n".join([LOREM_IPSUM.strip()] * 5)

    def _get_random_date(self):
        days = random.randint(0, 365)
        return timezone.now() - timedelta(days=days)

    def _create_articles(self, categories, tags, authors):
        for i in range(20):
            title = f"{random.choice(TITLES_PREFIX)} {random.choice(CATEGORIES)} {random.choice(TITLES_SUFFIX)}"
            if Article.objects.filter(title=title).exists():
                title = f"{title} {i}"
            
            article = Article.objects.create(
                title=title,
                slug=slugify(title),
                excerpt=LOREM_IPSUM[:200],
                content=self._generate_content(),
                category=random.choice(categories),
                author=random.choice(authors),
                published_date=self._get_random_date(),
                read_time=random.randint(5, 15),
                is_featured=random.choice([True, False])
            )
            article.tags.set(random.sample(tags, k=random.randint(1, 3)))

    def _create_blog_posts(self, categories, tags, authors):
        for i in range(15):
            title = f"Blog: {random.choice(TITLES_PREFIX)} {random.choice(TAGS)}"
            if BlogPost.objects.filter(title=title).exists():
                title = f"{title} {i}"
                
            post = BlogPost.objects.create(
                title=title,
                slug=slugify(title),
                excerpt=LOREM_IPSUM[:150],
                content=self._generate_content(),
                category=random.choice(categories),
                author=random.choice(authors),
                published_date=self._get_random_date(),
                read_time=random.randint(3, 10)
            )
            post.tags.set(random.sample(tags, k=random.randint(1, 3)))

    def _create_case_studies(self, tags):
        industries = ["Finance", "Healthcare", "Manufacturing", "Retail", "Energy"]
        for i in range(10):
            client = f"Client {i+1} Corp"
            industry = random.choice(industries)
            title = f"How {client} Transformed with {random.choice(TAGS)}"
            
            case = CaseStudy.objects.create(
                title=title,
                slug=slugify(title),
                client_name=client,
                industry=industry,
                challenge=LOREM_IPSUM[:300],
                solution=LOREM_IPSUM[:300],
                results=LOREM_IPSUM[:300],
                metric_1_label="Reduction in Costs",
                metric_1_value=f"{random.randint(10, 50)}%",
                metric_2_label="Increase in Revenue",
                metric_2_value=f"${random.randint(1, 10)}M",
                published_date=self._get_random_date(),
                is_featured=random.choice([True, False])
            )
            case.tags.set(random.sample(tags, k=random.randint(1, 3)))

    def _create_reports(self, tags, authors):
        types = Report.REPORT_TYPES
        for i in range(8):
            rtype = random.choice(types)[0]
            title = f"2025 {rtype} on {random.choice(CATEGORIES)} - {i}"
            
            report = Report.objects.create(
                title=title,
                slug=slugify(title),
                report_type=rtype,
                description=LOREM_IPSUM[:250],
                published_date=self._get_random_date(),
                year=2025,
                page_count=random.randint(20, 100)
            )
            report.tags.set(random.sample(tags, k=random.randint(1, 3)))

    def _create_whitepapers(self, authors):
        for i in range(5):
            title = f"Whitepaper: {random.choice(TITLES_PREFIX)} {random.choice(TAGS)} {i}"
            
            wp = Whitepaper.objects.create(
                title=title,
                slug=slugify(title),
                description=LOREM_IPSUM[:250],
                author=random.choice(authors),
                published_date=self._get_random_date(),
                page_count=random.randint(10, 30)
            )

    def _create_ebooks(self, authors):
        for i in range(4):
            title = f"The Definitive Guide to {random.choice(CATEGORIES)} - Edition {i}"
            
            ebook = Ebook.objects.create(
                title=title,
                slug=slugify(title),
                description=LOREM_IPSUM[:250],
                author=random.choice(authors),
                published_date=self._get_random_date(),
                page_count=random.randint(30, 80)
            )

    def _create_podcasts(self, tags):
        for i in range(10):
            title = f"Podcast: Discussing {random.choice(TAGS)} - Ep {i}"
            
            pod = Podcast.objects.create(
                title=title,
                slug=slugify(title),
                description=LOREM_IPSUM[:200],
                season_number=random.randint(1, 3),
                episode_number=i+1,
                duration=f"{random.randint(20, 60)}:00",
                published_date=self._get_random_date()
            )
            pod.tags.set(random.sample(tags, k=random.randint(1, 3)))

    def _create_videos(self, tags):
        types = Video.VIDEO_TYPES
        for i in range(12):
            vtype = random.choice(types)[0]
            title = f"{vtype}: {random.choice(TITLES_PREFIX)} {random.choice(CATEGORIES)} {i}"
            
            vid = Video.objects.create(
                title=title,
                slug=slugify(title),
                video_type=vtype,
                description=LOREM_IPSUM[:150],
                duration=f"{random.randint(5, 45)}:00",
                published_date=self._get_random_date(),
                view_count=random.randint(100, 5000)
            )
            vid.tags.set(random.sample(tags, k=random.randint(1, 3)))

    def _create_events(self):
        for i in range(5):
            year = 2026
            month = random.randint(1, 12)
            day = random.randint(1, 28)
            date = timezone.datetime(year, month, day).date()
            
            Event.objects.create(
                title=f"NextMenta {random.choice(CATEGORIES)} Summit - {i}",
                description=LOREM_IPSUM[:300],
                event_date=date,
                end_date=date,
                time="09:00 - 17:00",
                location="San Francisco, CA",
                is_virtual=False
            )
            
        for i in range(5):
             Webinar.objects.create(
                title=f"Webinar: {random.choice(TITLES_PREFIX)} {random.choice(TAGS)} {i}",
                description=LOREM_IPSUM[:300],
                event_date=timezone.now() + timedelta(days=30),
                duration="60 mins"
            )

    def _create_news(self):
        for i in range(5):
            PressRelease.objects.create(
                title=f"NextMenta Announces New {random.choice(CATEGORIES)} Partnership - {i}",
                slug=slugify(f"partnership-{i}"),
                content=self._generate_content(),
                subtitle=LOREM_IPSUM[:50],
                published_date=self._get_random_date()
            )
            
        for i in range(5):
            NewsItem.objects.create(
                title=f"NextMenta Featured in {random.choice(['Forbes', 'TechCrunch', 'Wired'])} - {i}",
                slug=slugify(f"news-{i}"),
                excerpt=LOREM_IPSUM[:150],
                external_url="https://example.com/news",
                published_date=self._get_random_date()
            )
