from django.test import TestCase
from django.urls import reverse

# Simple test to check if URLs are working
print("Testing URLs...")
print("Login URL:", reverse('login'))
print("Signup URL:", reverse('signup'))
print("Home URL:", reverse('home'))