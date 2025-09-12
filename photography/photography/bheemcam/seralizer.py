# bheemcam/serializers.py
from rest_framework import serializers
from .models import Gallery

class GallerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Gallery
        fields = ['id', 'title', 'description', 'category', 'image', 'video', 'is_featured', 'created_at']
