from django.db import models
from django.utils.text import slugify
from django.urls import reverse


# ============================================
# SERVICE CATEGORIES
# ============================================
class ServiceCategory(models.Model):
    """Main service categories (Strategy & Consulting, Engineering, etc.)"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    short_description = models.CharField(max_length=300, blank=True)
    icon = models.CharField(max_length=50, default="briefcase", help_text="Icon name (e.g., 'code', 'cloud', 'shield')")
    
    # Hero content
    hero_title = models.CharField(max_length=200, blank=True)
    hero_description = models.TextField(blank=True)
    
    # Stats (displayed on category page)
    stat_1_value = models.CharField(max_length=50, blank=True, help_text="e.g., '500+'")
    stat_1_label = models.CharField(max_length=100, blank=True, help_text="e.g., 'Projects Delivered'")
    stat_2_value = models.CharField(max_length=50, blank=True)
    stat_2_label = models.CharField(max_length=100, blank=True)
    stat_3_value = models.CharField(max_length=50, blank=True)
    stat_3_label = models.CharField(max_length=100, blank=True)
    stat_4_value = models.CharField(max_length=50, blank=True)
    stat_4_label = models.CharField(max_length=100, blank=True)
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Service Categories"
    
    def __str__(self):
        return self.name
    
    def get_absolute_url(self):
        return reverse('services:category_detail', kwargs={'category_slug': self.slug})
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


# ============================================
# SERVICES
# ============================================
class Service(models.Model):
    """Individual services within a category"""
    category = models.ForeignKey(ServiceCategory, on_delete=models.CASCADE, related_name='services')
    name = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    short_description = models.CharField(max_length=300, help_text="Brief description for cards")
    description = models.TextField(help_text="Full description for detail page")
    icon = models.CharField(max_length=50, default="check-circle", help_text="Icon name")
    
    # Hero section for detail page
    hero_title = models.CharField(max_length=200, blank=True, help_text="Override title for hero (optional)")
    hero_description = models.TextField(blank=True, help_text="Hero subtitle text")
    hero_video_url = models.URLField(blank=True, help_text="YouTube/Vimeo embed URL")
    hero_background_image = models.ImageField(upload_to='services/heroes/', blank=True, null=True)
    
    # Detail page content
    overview = models.TextField(blank=True, help_text="Overview section content")
    key_features = models.TextField(blank=True, help_text="Key features (one per line)")
    benefits = models.TextField(blank=True, help_text="Benefits list (one per line)")
    use_cases = models.TextField(blank=True, help_text="Use cases (one per line)")
    technologies = models.TextField(blank=True, help_text="Technologies used (one per line)")
    
    # Additional professional content
    target_audience = models.TextField(blank=True, help_text="Who is this for? (one per line)")
    engagement_models = models.TextField(blank=True, help_text="Engagement models (one per line)")
    
    # Stats for detail page
    stat_1_value = models.CharField(max_length=50, blank=True)
    stat_1_label = models.CharField(max_length=100, blank=True)
    stat_2_value = models.CharField(max_length=50, blank=True)
    stat_2_label = models.CharField(max_length=100, blank=True)
    stat_3_value = models.CharField(max_length=50, blank=True)
    stat_3_label = models.CharField(max_length=100, blank=True)
    stat_4_value = models.CharField(max_length=50, blank=True)
    stat_4_label = models.CharField(max_length=100, blank=True)
    
    # SEO
    meta_title = models.CharField(max_length=200, blank=True)
    meta_description = models.CharField(max_length=300, blank=True)
    
    # Display options
    show_packages = models.BooleanField(default=True)
    show_resources = models.BooleanField(default=True)
    show_quick_contact = models.BooleanField(default=True)
    
    order = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['category', 'order', 'name']
    
    def __str__(self):
        return f"{self.name} ({self.category.name})"
    
    def get_absolute_url(self):
        return reverse('services:service_detail', kwargs={'service_slug': self.slug})
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)
    
    def get_key_features_list(self):
        """Return key features as a list"""
        if self.key_features:
            return [f.strip() for f in self.key_features.split('\n') if f.strip()]
        return []
    
    def get_benefits_list(self):
        """Return benefits as a list"""
        if self.benefits:
            return [b.strip() for b in self.benefits.split('\n') if b.strip()]
        return []
    
    def get_use_cases_list(self):
        """Return use cases as a list"""
        if self.use_cases:
            return [u.strip() for u in self.use_cases.split('\n') if u.strip()]
        return []
    
    def get_technologies_list(self):
        """Return technologies as a list"""
        if self.technologies:
            return [t.strip() for t in self.technologies.split('\n') if t.strip()]
        return []
    
    def get_target_audience_list(self):
        """Return target audience as a list"""
        if self.target_audience:
            return [t.strip() for t in self.target_audience.split('\n') if t.strip()]
        return []
    
    def get_engagement_models_list(self):
        """Return engagement models as a list"""
        if self.engagement_models:
            return [e.strip() for e in self.engagement_models.split('\n') if e.strip()]
        return []


# ============================================
# SERVICE PROCESS / METHODOLOGY
# ============================================
class ServiceProcess(models.Model):
    """Process/methodology steps for a service"""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='process_steps')
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="check", help_text="Icon name")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Service Process Step"
        verbose_name_plural = "Service Process Steps"
    
    def __str__(self):
        return f"{self.service.name} - Step {self.order}: {self.title}"


# ============================================
# SERVICE DELIVERABLES
# ============================================
class ServiceDeliverable(models.Model):
    """Deliverables for a service"""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='deliverables')
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default="document", help_text="Icon name")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"{self.service.name} - {self.title}"


# ============================================
# SERVICE CASE STUDIES
# ============================================
class ServiceCaseStudy(models.Model):
    """Case studies linked to services"""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='case_studies')
    title = models.CharField(max_length=200)
    client_name = models.CharField(max_length=200, blank=True)
    industry = models.CharField(max_length=100, blank=True)
    challenge = models.TextField()
    solution = models.TextField()
    results = models.TextField()
    
    # Metrics
    metric_1_value = models.CharField(max_length=50, blank=True)
    metric_1_label = models.CharField(max_length=100, blank=True)
    metric_2_value = models.CharField(max_length=50, blank=True)
    metric_2_label = models.CharField(max_length=100, blank=True)
    metric_3_value = models.CharField(max_length=50, blank=True)
    metric_3_label = models.CharField(max_length=100, blank=True)
    
    image = models.ImageField(upload_to='services/case_studies/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-is_featured', 'order']
        verbose_name = "Service Case Study"
        verbose_name_plural = "Service Case Studies"
    
    def __str__(self):
        return f"{self.service.name} - {self.title}"


# ============================================
# SERVICE FAQ
# ============================================
class ServiceFAQ(models.Model):
    """FAQs for services"""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='faqs')
    question = models.CharField(max_length=300)
    answer = models.TextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Service FAQ"
        verbose_name_plural = "Service FAQs"
    
    def __str__(self):
        return f"{self.service.name} - {self.question[:50]}"


# ============================================
# SERVICE TESTIMONIALS
# ============================================
class ServiceTestimonial(models.Model):
    """Client testimonials for services"""
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='testimonials')
    client_name = models.CharField(max_length=200)
    client_title = models.CharField(max_length=200)
    client_company = models.CharField(max_length=200)
    quote = models.TextField()
    image = models.ImageField(upload_to='services/testimonials/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-is_featured', 'order']
    
    def __str__(self):
        return f"{self.service.name} - {self.client_name}"


# ============================================
# CLIENT LOGOS (Trust Indicators)
# ============================================
class ClientLogo(models.Model):
    """Client logos for trust indicators"""
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to='services/clients/', blank=True, null=True)
    logo_url = models.URLField(blank=True, help_text="External logo URL (if no uploaded file)")
    website_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Client Logo"
        verbose_name_plural = "Client Logos"
    
    def __str__(self):
        return self.name


# ============================================
# AWARDS & CERTIFICATIONS
# ============================================
class Award(models.Model):
    """Awards and certifications for credibility"""
    title = models.CharField(max_length=200)
    organization = models.CharField(max_length=200)
    year = models.CharField(max_length=10)
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to='services/awards/', blank=True, null=True)
    logo_url = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', '-year']
        verbose_name = "Award/Certification"
        verbose_name_plural = "Awards & Certifications"
    
    def __str__(self):
        return f"{self.title} - {self.organization} ({self.year})"


# ============================================
# SERVICE PACKAGES/TIERS
# ============================================
class ServicePackage(models.Model):
    """Pricing packages/tiers for services"""
    service = models.ForeignKey('Service', on_delete=models.CASCADE, related_name='packages')
    name = models.CharField(max_length=100)  # e.g., Starter, Professional, Enterprise
    description = models.TextField(blank=True)
    price_display = models.CharField(max_length=100, blank=True, help_text="e.g., '$5,000/mo', 'Custom Quote'")
    is_popular = models.BooleanField(default=False)
    features = models.TextField(help_text="Features included (one per line)")
    cta_text = models.CharField(max_length=50, default="Get Started")
    cta_url = models.CharField(max_length=200, blank=True)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Service Package"
        verbose_name_plural = "Service Packages"
    
    def __str__(self):
        return f"{self.service.name} - {self.name}"
    
    def get_features_list(self):
        if self.features:
            return [f.strip() for f in self.features.split('\n') if f.strip()]
        return []


# ============================================
# DOWNLOADABLE RESOURCES
# ============================================
class ServiceResource(models.Model):
    """Downloadable resources like whitepapers, brochures"""
    RESOURCE_TYPES = [
        ('whitepaper', 'Whitepaper'),
        ('brochure', 'Brochure'),
        ('case_study', 'Case Study'),
        ('ebook', 'E-Book'),
        ('guide', 'Guide'),
        ('datasheet', 'Datasheet'),
    ]
    
    service = models.ForeignKey('Service', on_delete=models.CASCADE, related_name='resources', null=True, blank=True)
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    resource_type = models.CharField(max_length=50, choices=RESOURCE_TYPES, default='whitepaper')
    file = models.FileField(upload_to='services/resources/', blank=True, null=True)
    external_url = models.URLField(blank=True, help_text="External download link")
    thumbnail = models.ImageField(upload_to='services/resources/thumbnails/', blank=True, null=True)
    requires_email = models.BooleanField(default=True, help_text="Require email to download")
    download_count = models.IntegerField(default=0)
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Service Resource"
        verbose_name_plural = "Service Resources"
    
    def __str__(self):
        return self.title


# ============================================
# SERVICES PAGE SETTINGS
# ============================================
class ServicesPageSettings(models.Model):
    """Global settings for services pages - singleton"""
    # Hero section
    hero_title = models.CharField(max_length=200, default="Comprehensive Digital Solutions")
    hero_description = models.TextField(default="End-to-end digital transformation services that help enterprises innovate, scale, and succeed in the digital age.")
    hero_video_url = models.URLField(blank=True, help_text="YouTube/Vimeo embed URL for hero background")
    hero_background_image = models.ImageField(upload_to='services/', blank=True, null=True)
    
    # Stats section
    stat_1_value = models.CharField(max_length=50, default="35+")
    stat_1_label = models.CharField(max_length=100, default="Service Offerings")
    stat_2_value = models.CharField(max_length=50, default="8")
    stat_2_label = models.CharField(max_length=100, default="Service Categories")
    stat_3_value = models.CharField(max_length=50, default="500+")
    stat_3_label = models.CharField(max_length=100, default="Projects Delivered")
    stat_4_value = models.CharField(max_length=50, default="50+")
    stat_4_label = models.CharField(max_length=100, default="Countries Served")
    
    # Client logos section
    show_client_logos = models.BooleanField(default=True)
    client_logos_title = models.CharField(max_length=200, default="Trusted by Industry Leaders")
    
    # Awards section
    show_awards = models.BooleanField(default=True)
    awards_title = models.CharField(max_length=200, default="Awards & Recognition")
    
    # Why choose section
    why_choose_title = models.CharField(max_length=200, default="Why Choose NextMenta Services")
    why_choose_description = models.TextField(default="We deliver exceptional value through expertise, innovation, and commitment to your success")
    
    # CTA section
    cta_title = models.CharField(max_length=200, default="Ready to Transform Your Business?")
    cta_description = models.TextField(default="Let's discuss how our comprehensive services can help you achieve your digital transformation goals.")
    
    # Contact form
    show_quick_contact = models.BooleanField(default=True)
    quick_contact_title = models.CharField(max_length=200, default="Get a Free Consultation")
    
    class Meta:
        verbose_name = "Services Page Settings"
        verbose_name_plural = "Services Page Settings"
    
    def __str__(self):
        return "Services Page Settings"
    
    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)
    
    @classmethod
    def get_instance(cls):
        obj, created = cls.objects.get_or_create(pk=1)
        return obj


# ============================================
# WHY CHOOSE US POINTS
# ============================================
class WhyChoosePoint(models.Model):
    """Why choose us points for services page"""
    title = models.CharField(max_length=100)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="check-circle", help_text="Icon name")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
        verbose_name = "Why Choose Point"
        verbose_name_plural = "Why Choose Points"
    
    def __str__(self):
        return self.title
