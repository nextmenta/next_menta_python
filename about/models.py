from django.db import models

# ============================================
# COMPANY INFO
# ============================================
class CompanyInfo(models.Model):
    """Core company information - singleton model"""
    name = models.CharField(max_length=200, default="NextMenta")
    tagline = models.CharField(max_length=500, blank=True)
    description = models.TextField(blank=True)
    mission = models.TextField(blank=True)
    vision = models.TextField(blank=True)
    founded_year = models.IntegerField(default=2009)
    
    # Stats
    clients_count = models.CharField(max_length=50, default="500+")
    countries_count = models.CharField(max_length=50, default="50+")
    employees_count = models.CharField(max_length=50, default="1000+")
    years_experience = models.CharField(max_length=50, default="15+")
    
    class Meta:
        verbose_name = "Company Info"
        verbose_name_plural = "Company Info"
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        # Ensure only one instance exists
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


# ============================================
# CORE VALUES
# ============================================
class CoreValue(models.Model):
    """Company core values"""
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, help_text="Icon name (e.g., 'shield', 'lightning', 'users')", default="star")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


# ============================================
# LEADERSHIP & TEAM
# ============================================
class LeadershipCategory(models.Model):
    """Categories for leadership (Executive, Regional, etc.)"""
    name = models.CharField(max_length=100)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name_plural = "Leadership Categories"
    
    def __str__(self):
        return self.name


class TeamMember(models.Model):
    """Leadership team members"""
    CATEGORY_CHOICES = [
        ('executive', 'Executive Leadership'),
        ('board', 'Board of Directors'),
        ('regional', 'Regional Leadership'),
    ]
    
    name = models.CharField(max_length=200)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='executive')
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='team/', blank=True, null=True)
    linkedin_url = models.URLField(blank=True)
    location = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return f"{self.name} - {self.title}"


# ============================================
# BOARD COMMITTEES
# ============================================
class BoardCommittee(models.Model):
    """Board committees"""
    name = models.CharField(max_length=200)
    description = models.TextField()
    chair = models.ForeignKey(TeamMember, on_delete=models.SET_NULL, null=True, blank=True, related_name='committees_chaired')
    icon = models.CharField(max_length=50, default="clipboard")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.name


# ============================================
# HISTORY & MILESTONES
# ============================================
class Milestone(models.Model):
    """Company milestones/history timeline"""
    year = models.IntegerField()
    title = models.CharField(max_length=200)
    description = models.TextField()
    is_major = models.BooleanField(default=False, help_text="Major milestone gets highlighted")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-year']
    
    def __str__(self):
        return f"{self.year} - {self.title}"


# ============================================
# AWARDS & RECOGNITION
# ============================================
class Award(models.Model):
    """Company awards and recognition"""
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200, help_text="Awarding organization")
    year = models.IntegerField()
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default="trophy")
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-year', 'title']
    
    def __str__(self):
        return f"{self.title} ({self.year})"


# ============================================
# LOCATIONS
# ============================================
class Location(models.Model):
    """Office locations"""
    LOCATION_TYPE_CHOICES = [
        ('headquarters', 'Headquarters'),
        ('regional', 'Regional Office'),
        ('delivery', 'Delivery Center'),
        ('sales', 'Sales Office'),
    ]
    
    name = models.CharField(max_length=200)
    location_type = models.CharField(max_length=50, choices=LOCATION_TYPE_CHOICES, default='regional')
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    address = models.TextField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'country', 'city']
    
    def __str__(self):
        return f"{self.name} - {self.city}, {self.country}"


# ============================================
# PARTNERS & ALLIANCES
# ============================================
class Partner(models.Model):
    """Technology partners and alliances"""
    PARTNER_TYPE_CHOICES = [
        ('technology', 'Technology Partner'),
        ('cloud', 'Cloud Partner'),
        ('consulting', 'Consulting Partner'),
        ('strategic', 'Strategic Alliance'),
    ]
    
    name = models.CharField(max_length=200)
    partner_type = models.CharField(max_length=50, choices=PARTNER_TYPE_CHOICES, default='technology')
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='partners/', blank=True, null=True)
    website_url = models.URLField(blank=True)
    partnership_level = models.CharField(max_length=100, blank=True, help_text="e.g., Gold, Platinum, Premier")
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name


# ============================================
# CORPORATE RESPONSIBILITY
# ============================================
class CorporateResponsibilityArea(models.Model):
    """CSR areas (sustainability, community, etc.)"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="globe")
    content = models.TextField(blank=True, help_text="Detailed content for the page")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "CSR Area"
        verbose_name_plural = "CSR Areas"
    
    def __str__(self):
        return self.title


class CSRInitiative(models.Model):
    """CSR initiatives and programs"""
    area = models.ForeignKey(CorporateResponsibilityArea, on_delete=models.CASCADE, related_name='initiatives')
    title = models.CharField(max_length=200)
    description = models.TextField()
    impact_stats = models.CharField(max_length=200, blank=True, help_text="e.g., '10,000 students trained'")
    is_active = models.BooleanField(default=True)
    
    def __str__(self):
        return self.title


# ============================================
# CULTURE & DIVERSITY
# ============================================
class CultureValue(models.Model):
    """Culture and life at company values"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="heart")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


class DiversityMetric(models.Model):
    """Diversity and inclusion metrics"""
    title = models.CharField(max_length=200)
    value = models.CharField(max_length=50)
    description = models.CharField(max_length=300, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.title}: {self.value}"


class EmployeeBenefit(models.Model):
    """Employee benefits for life at company"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="gift")
    category = models.CharField(max_length=100, blank=True, help_text="e.g., Health, Learning, Wellness")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


# ============================================
# ETHICS & COMPLIANCE
# ============================================
class EthicsPolicy(models.Model):
    """Ethics and compliance policies"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    summary = models.TextField()
    content = models.TextField(help_text="Full policy content")
    icon = models.CharField(max_length=50, default="shield-check")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order']
        verbose_name_plural = "Ethics Policies"
    
    def __str__(self):
        return self.title


# ============================================
# NEWS & PRESS
# ============================================
class NewsCategory(models.Model):
    """News categories"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    
    class Meta:
        verbose_name_plural = "News Categories"
    
    def __str__(self):
        return self.name


class NewsArticle(models.Model):
    """Company news and press releases"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(NewsCategory, on_delete=models.SET_NULL, null=True, blank=True)
    excerpt = models.TextField(max_length=500)
    content = models.TextField()
    image = models.ImageField(upload_to='news/', blank=True, null=True)
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title


class PressResource(models.Model):
    """Press kit resources"""
    RESOURCE_TYPE_CHOICES = [
        ('logo', 'Logo'),
        ('fact_sheet', 'Fact Sheet'),
        ('executive_bio', 'Executive Bio'),
        ('media_kit', 'Media Kit'),
        ('other', 'Other'),
    ]
    
    title = models.CharField(max_length=200)
    resource_type = models.CharField(max_length=50, choices=RESOURCE_TYPE_CHOICES)
    description = models.TextField(blank=True)
    file = models.FileField(upload_to='press/', blank=True, null=True)
    external_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


# ============================================
# CAREERS (About Section)
# ============================================
class CareerBenefit(models.Model):
    """Career benefits for careers overview"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="briefcase")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


class LearningProgram(models.Model):
    """Talent development programs"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    program_type = models.CharField(max_length=100, blank=True, help_text="e.g., Leadership, Technical, Onboarding")
    duration = models.CharField(max_length=100, blank=True)
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


# ============================================
# EXPERTISE AREAS
# ============================================
class ExpertiseArea(models.Model):
    """Technology expertise areas"""
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default="code")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title
