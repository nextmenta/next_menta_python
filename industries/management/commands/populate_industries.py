from django.core.management.base import BaseCommand
from industries.models import Industry, ServiceOffering
from django.utils.text import slugify

class Command(BaseCommand):
    help = 'Populates the Industry models with initial data'

    def handle(self, *args, **kwargs):
        industries_data = [
            # Consumer & Retail
            {"name": "Consumer Goods", "slug": "consumer", "category": "consumer"},
            {"name": "Retail", "slug": "retail", "category": "consumer"},
            {"name": "E-Commerce", "slug": "ecommerce", "category": "consumer"},
            # Financial
            {"name": "Financial Services", "slug": "financial-services", "category": "financial"},
            {"name": "Banking", "slug": "banking", "category": "financial"},
            {"name": "Insurance", "slug": "insurance", "category": "financial"},
            # Healthcare
            {"name": "Healthcare", "slug": "healthcare", "category": "healthcare"},
            {"name": "Life Sciences", "slug": "life-sciences", "category": "healthcare"},
            {"name": "Pharmaceuticals", "slug": "pharmaceuticals", "category": "healthcare"},
            # Telecom & Media
            {"name": "Telecom & Media", "slug": "telecom-media", "category": "telecom_media"},
            {"name": "Media & Entertainment", "slug": "media-entertainment", "category": "telecom_media"},
            {"name": "Gaming & Esports", "slug": "gaming-esports", "category": "telecom_media"},
            # Manufacturing
            {"name": "Manufacturing", "slug": "manufacturing", "category": "manufacturing"},
            {"name": "Automotive", "slug": "automotive", "category": "manufacturing"},
            {"name": "Aerospace & Defense", "slug": "aerospace", "category": "manufacturing"},
            {"name": "Industrial IoT", "slug": "industrial-iot", "category": "manufacturing"},
            # Energy
            {"name": "Energy", "slug": "energy", "category": "energy"},
            {"name": "Utilities", "slug": "utilities", "category": "energy"},
            {"name": "Sustainability", "slug": "sustainability", "category": "energy"},
            # Travel
            {"name": "Travel & Hospitality", "slug": "travel-hospitality", "category": "transportation"},
            {"name": "Transportation", "slug": "transportation", "category": "transportation"},
            {"name": "Logistics & Supply Chain", "slug": "logistics-supply-chain", "category": "transportation"},
            # Public Sector
            {"name": "Public Sector", "slug": "public-sector", "category": "public_sector"},
            {"name": "Government", "slug": "government", "category": "public_sector"},
            {"name": "Education", "slug": "education", "category": "public_sector"},
            # Tech
            {"name": "Software & High Tech", "slug": "software-hightech", "category": "tech"},
            {"name": "Electronics", "slug": "electronics", "category": "tech"},
            {"name": "SaaS", "slug": "saas", "category": "tech"},
            # Real Estate
            {"name": "Real Estate", "slug": "real-estate", "category": "real_estate"},
            {"name": "Construction", "slug": "construction", "category": "real_estate"},
            # Agriculture
            {"name": "Agriculture", "slug": "agriculture", "category": "agriculture"},
            {"name": "Food & Beverage", "slug": "food-beverage", "category": "agriculture"},
            {"name": "CPG", "slug": "cpg", "category": "agriculture"},
            # Nonprofit
            {"name": "Nonprofit", "slug": "nonprofit", "category": "nonprofit"},
        ]

        for data in industries_data:
            industry, created = Industry.objects.update_or_create(
                slug=data['slug'],
                defaults={
                    'name': data['name'],
                    'category': data['category'],
                    'description': f"Leading solutions for the {data['name']} industry. We help organizations transform and thrive in the digital age.",
                    'content': f"<p>NextMenta provides cutting-edge technology and consulting services tailored for the <strong>{data['name']}</strong> sector. Our experts understand the unique challenges and opportunities in this space.</p><h3>Why Choose Us?</h3><ul><li>Deep industry expertise</li><li>Innovative technology solutions</li><li>Proven track record of success</li></ul>",
                    'is_active': True
                }
            )
            if created:
                self.stdout.write(self.style.SUCCESS(f"Created industry: {industry.name}"))
                # Add sample offerings
                ServiceOffering.objects.create(
                    industry=industry,
                    title="Digital Transformation",
                    description="Modernize your operations and customer experiences.",
                    icon="fas fa-digital-tachograph"
                )
                ServiceOffering.objects.create(
                    industry=industry,
                    title="Data Analytics",
                    description="Unlock insights from your data to drive decision making.",
                    icon="fas fa-chart-line"
                )
            else:
                self.stdout.write(f"Industry {industry.name} already exists.")

        self.stdout.write(self.style.SUCCESS('Successfully populated industries.'))
