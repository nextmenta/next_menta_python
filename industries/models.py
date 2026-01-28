from django.db import models
from django.urls import reverse

class Industry(models.Model):
    CATEGORY_CHOICES = [
        ('consumer', 'Consumer & Retail'),
        ('financial', 'Financial Services'),
        ('healthcare', 'Healthcare & Life Sciences'),
        ('telecom_media', 'Telecom, Media & Entertainment'),
        ('manufacturing', 'Manufacturing & Industrial'),
        ('energy', 'Energy & Sustainability'),
        ('transportation', 'Travel, Transport & Logistics'),
        ('public_sector', 'Public Sector & Education'),
        ('tech', 'Technology'),
        ('real_estate', 'Real Estate & Construction'),
        ('agriculture', 'Food & Agriculture'),
        ('nonprofit', 'Nonprofit & NGOs'),
    ]

    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='tech')
    description = models.TextField(help_text="Short description for list views")
    content = models.TextField(help_text="Main content (HTML supported)")
    image = models.ImageField(upload_to='industries/', blank=True, null=True)
    icon = models.CharField(max_length=100, blank=True, help_text="FontAwesome or similar icon class")
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Industries"
        ordering = ['name']

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse('industries:detail', kwargs={'slug': self.slug})

class ServiceOffering(models.Model):
    industry = models.ForeignKey(Industry, on_delete=models.CASCADE, related_name='offerings')
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=100, blank=True)
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return f"{self.industry.name} - {self.title}"
