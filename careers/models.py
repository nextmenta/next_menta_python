from django.db import models
from django.utils.text import slugify
from django.urls import reverse

# ============================================
# JOB LISTINGS
# ============================================
class JobCategory(models.Model):
    """Job categories (Engineering, Design, Consulting, etc.)"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default="briefcase")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = "Job Categories"
    
    def __str__(self):
        return self.name


class JobLocation(models.Model):
    """Job locations/offices"""
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    region = models.CharField(max_length=100, blank=True, help_text="e.g., North America, Europe")
    is_remote = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['country', 'city']
        unique_together = ['city', 'country']
    
    def __str__(self):
        if self.is_remote:
            return f"Remote - {self.country}"
        return f"{self.city}, {self.country}"


class Job(models.Model):
    """Job postings"""
    EMPLOYMENT_TYPE_CHOICES = [
        ('full_time', 'Full-time'),
        ('part_time', 'Part-time'),
        ('contract', 'Contract'),
        ('internship', 'Internship'),
        ('graduate', 'Graduate Program'),
    ]
    
    EXPERIENCE_LEVEL_CHOICES = [
        ('entry', 'Entry Level'),
        ('mid', 'Mid Level'),
        ('senior', 'Senior Level'),
        ('lead', 'Lead/Principal'),
        ('executive', 'Executive'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    category = models.ForeignKey(JobCategory, on_delete=models.CASCADE, related_name='jobs')
    location = models.ForeignKey(JobLocation, on_delete=models.CASCADE, related_name='jobs')
    employment_type = models.CharField(max_length=50, choices=EMPLOYMENT_TYPE_CHOICES, default='full_time')
    experience_level = models.CharField(max_length=50, choices=EXPERIENCE_LEVEL_CHOICES, default='mid')
    
    # Job Details
    description = models.TextField()
    responsibilities = models.TextField(help_text="One per line or HTML list")
    requirements = models.TextField(help_text="One per line or HTML list")
    nice_to_have = models.TextField(blank=True, help_text="Optional skills")
    
    # Compensation
    salary_min = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_max = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    salary_currency = models.CharField(max_length=10, default="USD")
    
    # Metadata
    posted_date = models.DateField(auto_now_add=True)
    application_deadline = models.DateField(null=True, blank=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    views_count = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['-posted_date', '-is_featured']
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(f"{self.title}-{self.location.city}")
        super().save(*args, **kwargs)
    
    def get_absolute_url(self):
        return reverse('careers:job_detail', kwargs={'job_slug': self.slug})
    
    def __str__(self):
        return f"{self.title} - {self.location}"


# ============================================
# BENEFITS & PERKS
# ============================================
class BenefitCategory(models.Model):
    """Benefit categories"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    icon = models.CharField(max_length=50, default="gift")
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name_plural = "Benefit Categories"
    
    def __str__(self):
        return self.name


class Benefit(models.Model):
    """Employee benefits"""
    category = models.ForeignKey(BenefitCategory, on_delete=models.CASCADE, related_name='benefits')
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="check-circle")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['category', 'order']
    
    def __str__(self):
        return self.title


# ============================================
# CAREER PATHS
# ============================================
class CareerPath(models.Model):
    """Career progression paths"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    category = models.ForeignKey(JobCategory, on_delete=models.CASCADE, related_name='career_paths')
    description = models.TextField()
    icon = models.CharField(max_length=50, default="trending-up")
    
    # Path Details
    entry_requirements = models.TextField(blank=True)
    typical_progression = models.TextField(blank=True, help_text="Career progression timeline")
    skills_needed = models.TextField(blank=True)
    
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title


# ============================================
# LEARNING & DEVELOPMENT
# ============================================
class LearningProgram(models.Model):
    """Training and development programs"""
    PROGRAM_TYPE_CHOICES = [
        ('technical', 'Technical Training'),
        ('leadership', 'Leadership Development'),
        ('onboarding', 'Onboarding'),
        ('certification', 'Certification'),
        ('mentorship', 'Mentorship'),
        ('workshop', 'Workshop'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    program_type = models.CharField(max_length=50, choices=PROGRAM_TYPE_CHOICES)
    description = models.TextField()
    duration = models.CharField(max_length=100, blank=True, help_text="e.g., 6 weeks, 3 months")
    
    # Program Details
    objectives = models.TextField(blank=True)
    target_audience = models.CharField(max_length=200, blank=True)
    prerequisites = models.TextField(blank=True)
    
    icon = models.CharField(max_length=50, default="book-open")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', 'title']
    
    def __str__(self):
        return self.title


# ============================================
# HIRING PROCESS
# ============================================
class HiringStage(models.Model):
    """Stages in the hiring process"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    duration = models.CharField(max_length=100, blank=True, help_text="e.g., 1-2 days")
    tips = models.TextField(blank=True, help_text="Tips for candidates")
    icon = models.CharField(max_length=50, default="clipboard-check")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return f"Stage {self.order}: {self.title}"


# ============================================
# EMPLOYEE TESTIMONIALS
# ============================================
class EmployeeTestimonial(models.Model):
    """Employee stories and testimonials"""
    employee_name = models.CharField(max_length=200)
    job_title = models.CharField(max_length=200)
    department = models.CharField(max_length=100, blank=True)
    location = models.CharField(max_length=100, blank=True)
    
    testimonial = models.TextField()
    quote = models.CharField(max_length=500, blank=True, help_text="Short highlight quote")
    
    photo = models.ImageField(upload_to='testimonials/', blank=True, null=True)
    video_url = models.URLField(blank=True)
    
    years_at_company = models.IntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-is_featured', '-created_at']
    
    def __str__(self):
        return f"{self.employee_name} - {self.job_title}"


# ============================================
# EVENTS
# ============================================
class CareerEvent(models.Model):
    """Career fairs, webinars, hiring events"""
    EVENT_TYPE_CHOICES = [
        ('career_fair', 'Career Fair'),
        ('webinar', 'Webinar'),
        ('workshop', 'Workshop'),
        ('info_session', 'Information Session'),
        ('networking', 'Networking Event'),
        ('hackathon', 'Hackathon'),
    ]
    
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    event_type = models.CharField(max_length=50, choices=EVENT_TYPE_CHOICES)
    description = models.TextField()
    
    # Event Details
    event_date = models.DateTimeField()
    end_date = models.DateTimeField(null=True, blank=True)
    location = models.CharField(max_length=200, help_text="Physical location or 'Virtual'")
    registration_url = models.URLField(blank=True)
    
    # Metadata
    is_virtual = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['event_date']
        verbose_name = "Career Event"
    
    def __str__(self):
        return f"{self.title} - {self.event_date.strftime('%Y-%m-%d')}"


# ============================================
# FAQS
# ============================================
class CareerFAQCategory(models.Model):
    """FAQ categories"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(unique=True)
    order = models.IntegerField(default=0)
    
    class Meta:
        ordering = ['order']
        verbose_name = "FAQ Category"
        verbose_name_plural = "FAQ Categories"
    
    def __str__(self):
        return self.name


class CareerFAQ(models.Model):
    """Frequently asked questions about careers"""
    category = models.ForeignKey(CareerFAQCategory, on_delete=models.CASCADE, related_name='faqs')
    question = models.CharField(max_length=300)
    answer = models.TextField()
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['category', 'order']
        verbose_name = "FAQ"
        verbose_name_plural = "FAQs"
    
    def __str__(self):
        return self.question


# ============================================
# DIVERSITY & INCLUSION
# ============================================
class DiversityInitiative(models.Model):
    """D&I programs and initiatives"""
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True)
    description = models.TextField()
    impact = models.CharField(max_length=200, blank=True, help_text="e.g., '50% women in leadership'")
    icon = models.CharField(max_length=50, default="users")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


# ============================================
# OFFICE CULTURE
# ============================================
class CultureValue(models.Model):
    """Company culture values"""
    title = models.CharField(max_length=200)
    description = models.TextField()
    icon = models.CharField(max_length=50, default="heart")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order']
    
    def __str__(self):
        return self.title


class OfficePhoto(models.Model):
    """Office and team photos"""
    title = models.CharField(max_length=200)
    description = models.CharField(max_length=500, blank=True)
    photo = models.ImageField(upload_to='office_photos/')
    location = models.CharField(max_length=100, blank=True)
    category = models.CharField(max_length=100, blank=True, help_text="e.g., Office, Team Event, Workspace")
    order = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['order', '-id']
    
    def __str__(self):
        return self.title


# ============================================
# JOB APPLICATIONS
# ============================================
class JobApplication(models.Model):
    """Job application submissions"""
    
    # Applicant Information
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    
    # Professional Information
    current_company = models.CharField(max_length=200, blank=True)
    current_position = models.CharField(max_length=200, blank=True)
    years_of_experience = models.IntegerField(default=0)
    
    # Application Details
    job = models.ForeignKey('Job', on_delete=models.CASCADE, related_name='applications')
    resume = models.FileField(upload_to='resumes/%Y/%m/', blank=True, null=True)
    cover_letter = models.TextField(blank=True)
    portfolio_url = models.URLField(blank=True)
    linkedin_url = models.URLField(blank=True)
    
    # Additional Information
    how_did_you_hear = models.CharField(max_length=200, blank=True, help_text='How did you hear about this position?')
    available_start_date = models.DateField(blank=True, null=True)
    salary_expectation = models.CharField(max_length=100, blank=True)
    
    # Status
    STATUS_CHOICES = [
        ('submitted', 'Submitted'),
        ('reviewing', 'Under Review'),
        ('interview', 'Interview Scheduled'),
        ('offer', 'Offer Extended'),
        ('accepted', 'Offer Accepted'),
        ('rejected', 'Rejected'),
        ('withdrawn', 'Withdrawn'),
    ]
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='submitted')
    
    # Metadata
    submitted_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    notes = models.TextField(blank=True, help_text='Internal notes (not visible to applicant)')
    
    class Meta:
        ordering = ['-submitted_at']
        verbose_name = 'Job Application'
        verbose_name_plural = 'Job Applications'
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.job.title}"
    
    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
