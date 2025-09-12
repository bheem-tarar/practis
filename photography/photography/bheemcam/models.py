from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils import timezone

class User(AbstractUser):
    """
    Custom user model for the photography website.
    Extends Django's AbstractUser to allow future customizations.
    """

    # Extra fields for photography site
    profile_picture = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    bio = models.TextField(blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    instagram = models.URLField(blank=True, null=True)
    facebook = models.URLField(blank=True, null=True)
    is_photographer = models.BooleanField(default=False)
    is_client = models.BooleanField(default=True)

    def __str__(self):
        return self.username

class Gallery(models.Model):
    CATEGORY_CHOICES = [
        ('wedding', 'Wedding Photography'),
        ('portrait', 'Portrait Photography'),
        ('event', 'Event Photography'),
        ('product', 'Product Photography'),
    ]
    
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    image = models.ImageField(upload_to='gallery/images/', blank=True, null=True)
    video = models.FileField(upload_to='gallery/videos/', blank=True, null=True, help_text='Upload video files only (.mp4, .mov, .avi)')
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(default=timezone.now)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Galleries'
    
    def __str__(self):
        return self.title
    
    def clean(self):
        if self.video:
            valid_extensions = ['.mp4', '.mov', '.avi', '.mkv', '.webm']
            import os
            ext = os.path.splitext(self.video.name)[1].lower()
            if ext not in valid_extensions:
                from django.core.exceptions import ValidationError
                raise ValidationError('Only video files are allowed (.mp4, .mov, .avi, .mkv, .webm)')
