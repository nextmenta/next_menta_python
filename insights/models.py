from django.db import models
from django.utils.text import slugify


# ============================================
# CATEGORIES & TAGS
# ============================================
class Category(models.Model):
    """Content categories"""
    name = models.CharField(max_length=100)
    slug = models.SlugField(max_length=100, unique=True, blank=True)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True, help_text="Icon class or name")
    color = models.CharField(max_length=20, blank=True, help_text="Hex color code")
    order = models.PositiveIntegerField(default=0)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Categories"
        ordering = ['order', 'name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


class Tag(models.Model):
    """Content tags for filtering"""
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50, unique=True, blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


# ============================================
# AUTHORS
# ============================================
class Author(models.Model):
    """Content authors"""
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    title = models.CharField(max_length=200, blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to='authors/', blank=True, null=True)
    email = models.EmailField(blank=True)
    linkedin_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)


# ============================================
# ARTICLES & BLOG POSTS
# ============================================
class Article(models.Model):
    """In-depth articles and thought pieces"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    subtitle = models.CharField(max_length=500, blank=True)
    excerpt = models.TextField(blank=True, help_text="Short summary for listings")
    content = models.TextField(blank=True)
    
    featured_image = models.ImageField(upload_to='articles/', blank=True, null=True)
    
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    read_time = models.PositiveIntegerField(default=5, help_text="Estimated read time in minutes")
    
    published_date = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class BlogPost(models.Model):
    """Blog posts - shorter, more casual content"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    excerpt = models.TextField(blank=True)
    content = models.TextField(blank=True)
    
    featured_image = models.ImageField(upload_to='blogs/', blank=True, null=True)
    
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    read_time = models.PositiveIntegerField(default=3)
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


# ============================================
# CASE STUDIES
# ============================================
class CaseStudy(models.Model):
    """Customer success stories"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    client_name = models.CharField(max_length=200)
    client_logo = models.ImageField(upload_to='clients/', blank=True, null=True)
    industry = models.CharField(max_length=100)
    
    challenge = models.TextField(help_text="The client's challenge")
    solution = models.TextField(help_text="How NextMenta solved it")
    results = models.TextField(help_text="The outcomes achieved")
    
    # Key metrics
    metric_1_value = models.CharField(max_length=50, blank=True)
    metric_1_label = models.CharField(max_length=100, blank=True)
    metric_2_value = models.CharField(max_length=50, blank=True)
    metric_2_label = models.CharField(max_length=100, blank=True)
    metric_3_value = models.CharField(max_length=50, blank=True)
    metric_3_label = models.CharField(max_length=100, blank=True)
    
    featured_image = models.ImageField(upload_to='case_studies/', blank=True, null=True)
    testimonial = models.TextField(blank=True)
    testimonial_author = models.CharField(max_length=200, blank=True)
    testimonial_title = models.CharField(max_length=200, blank=True)
    
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "Case Studies"
        ordering = ['-published_date']
    
    def __str__(self):
        return f"{self.client_name}: {self.title}"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


# ============================================
# DOWNLOADABLE RESOURCES
# ============================================
class Report(models.Model):
    """Industry reports and research"""
    REPORT_TYPES = [
        ('industry', 'Industry Report'),
        ('research', 'Research Report'),
        ('annual', 'Annual Report'),
        ('market', 'Market Analysis'),
        ('benchmark', 'Benchmark Report'),
    ]
    
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    report_type = models.CharField(max_length=50, choices=REPORT_TYPES, default='industry')
    description = models.TextField(blank=True)
    
    cover_image = models.ImageField(upload_to='reports/', blank=True, null=True)
    file = models.FileField(upload_to='reports/files/', blank=True, null=True)
    
    page_count = models.PositiveIntegerField(default=0)
    year = models.PositiveIntegerField()
    
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_gated = models.BooleanField(default=True, help_text="Require email to download")
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Whitepaper(models.Model):
    """Technical whitepapers"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    description = models.TextField(blank=True)
    
    cover_image = models.ImageField(upload_to='whitepapers/', blank=True, null=True)
    file = models.FileField(upload_to='whitepapers/files/', blank=True, null=True)
    
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    page_count = models.PositiveIntegerField(default=0)
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_gated = models.BooleanField(default=True)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Ebook(models.Model):
    """E-books and guides"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    description = models.TextField(blank=True)
    
    cover_image = models.ImageField(upload_to='ebooks/', blank=True, null=True)
    file = models.FileField(upload_to='ebooks/files/', blank=True, null=True)
    
    author = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    page_count = models.PositiveIntegerField(default=0)
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_gated = models.BooleanField(default=True)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


# ============================================
# MEDIA CONTENT
# ============================================
class Podcast(models.Model):
    """Podcast episodes"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    description = models.TextField(blank=True)
    
    episode_number = models.PositiveIntegerField(default=1)
    season_number = models.PositiveIntegerField(default=1)
    duration = models.CharField(max_length=20, blank=True, help_text="e.g., '45:30'")
    
    cover_image = models.ImageField(upload_to='podcasts/', blank=True, null=True)
    audio_url = models.URLField(blank=True)
    spotify_url = models.URLField(blank=True)
    apple_url = models.URLField(blank=True)
    
    host = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True, related_name='hosted_podcasts')
    guests = models.ManyToManyField(Author, blank=True, related_name='guest_podcasts')
    
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return f"S{self.season_number}E{self.episode_number}: {self.title}"
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class Video(models.Model):
    """Video content"""
    VIDEO_TYPES = [
        ('tutorial', 'Tutorial'),
        ('interview', 'Interview'),
        ('webinar', 'Webinar Recording'),
        ('demo', 'Product Demo'),
        ('conference', 'Conference Talk'),
        ('explainer', 'Explainer'),
    ]
    
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    video_type = models.CharField(max_length=50, choices=VIDEO_TYPES, default='tutorial')
    description = models.TextField(blank=True)
    
    duration = models.CharField(max_length=20, blank=True)
    
    thumbnail = models.ImageField(upload_to='videos/', blank=True, null=True)
    video_url = models.URLField(blank=True, help_text="YouTube, Vimeo, or direct URL")
    embed_code = models.TextField(blank=True)
    
    speaker = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True)
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    published_date = models.DateField()
    view_count = models.PositiveIntegerField(default=0)
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


# ============================================
# EVENTS
# ============================================
class Event(models.Model):
    """Events and conferences"""
    EVENT_TYPES = [
        ('conference', 'Conference'),
        ('summit', 'Summit'),
        ('workshop', 'Workshop'),
        ('meetup', 'Meetup'),
        ('virtual', 'Virtual Event'),
    ]
    
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    event_type = models.CharField(max_length=50, choices=EVENT_TYPES, default='conference')
    description = models.TextField(blank=True)
    
    event_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    time = models.CharField(max_length=100, blank=True)
    timezone = models.CharField(max_length=50, default='ET')
    
    location = models.CharField(max_length=300, blank=True)
    venue = models.CharField(max_length=200, blank=True)
    is_virtual = models.BooleanField(default=False)
    
    featured_image = models.ImageField(upload_to='events/', blank=True, null=True)
    registration_url = models.URLField(blank=True)
    
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['event_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    @property
    def is_upcoming(self):
        from django.utils import timezone
        return self.event_date >= timezone.now().date()


class Webinar(models.Model):
    """Webinars"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    description = models.TextField(blank=True)
    
    event_date = models.DateTimeField()
    duration = models.CharField(max_length=50, blank=True, help_text="e.g., '60 mins'")
    
    featured_image = models.ImageField(upload_to='webinars/', blank=True, null=True)
    registration_url = models.URLField(blank=True)
    webinar_url = models.URLField(blank=True)
    recording_url = models.URLField(blank=True)
    
    host = models.ForeignKey(Author, on_delete=models.SET_NULL, null=True, blank=True, related_name='hosted_webinars')
    speakers = models.ManyToManyField(Author, blank=True, related_name='webinar_appearances')
    
    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True, blank=True)
    tags = models.ManyToManyField(Tag, blank=True)
    
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-event_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
    
    @property
    def is_upcoming(self):
        from django.utils import timezone
        return self.event_date >= timezone.now()


# ============================================
# NEWS & PRESS
# ============================================
class PressRelease(models.Model):
    """Press releases"""
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    subtitle = models.CharField(max_length=500, blank=True)
    content = models.TextField()
    
    published_date = models.DateField()
    location = models.CharField(max_length=100, blank=True, help_text="e.g., 'San Francisco, CA'")
    
    contact_name = models.CharField(max_length=200, blank=True)
    contact_email = models.EmailField(blank=True)
    
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)


class NewsItem(models.Model):
    """Company news and announcements"""
    NEWS_TYPES = [
        ('announcement', 'Announcement'),
        ('award', 'Award'),
        ('partnership', 'Partnership'),
        ('product', 'Product News'),
        ('company', 'Company Update'),
    ]
    
    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True, blank=True)
    news_type = models.CharField(max_length=50, choices=NEWS_TYPES, default='announcement')
    excerpt = models.TextField(blank=True)
    content = models.TextField(blank=True)
    
    featured_image = models.ImageField(upload_to='news/', blank=True, null=True)
    external_url = models.URLField(blank=True, help_text="Link to external coverage")
    source = models.CharField(max_length=200, blank=True, help_text="Source publication if external")
    
    published_date = models.DateField()
    is_featured = models.BooleanField(default=False)
    is_published = models.BooleanField(default=True)
    
    class Meta:
        verbose_name_plural = "News Items"
        ordering = ['-published_date']
    
    def __str__(self):
        return self.title
    
    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.title)
        super().save(*args, **kwargs)
