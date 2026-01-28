from django.db import models

class ContactMessage(models.Model):
    SERVICE_CHOICES = [
        ('strategy', 'Strategy & Consulting'),
        ('engineering', 'Engineering & Development'),
        ('cloud', 'Cloud Solutions'),
        ('ai', 'AI & Data Analytics'),
        ('security', 'Cybersecurity'),
        ('design', 'Design & Experience'),
        ('managed', 'Managed Services'),
        ('emerging', 'Emerging Technologies'),
        ('other', 'Other'),
    ]

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    company = models.CharField(max_length=200, blank=True)
    phone = models.CharField(max_length=50, blank=True)
    service_interest = models.CharField(max_length=50, choices=SERVICE_CHOICES, blank=True)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - {self.email}"

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Contact Message"
        verbose_name_plural = "Contact Messages"

class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.email

    class Meta:
        ordering = ['-subscribed_at']
        verbose_name = "Newsletter Subscriber"
        verbose_name_plural = "Newsletter Subscribers"
