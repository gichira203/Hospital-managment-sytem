#!/usr/bin/env python
import os
import sys
import django
from django.conf import settings
from django.core.management import execute_from_command_line

def test_app():
    """Test the Django application"""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hospitalmanagmentsystem.settings')
    
    try:
        from django.test.utils import get_runner
        from django.urls import reverse
        
        # Test URL resolution
        print("Testing URL resolution...")
        print(f"Home URL: {reverse('index')}")
        print(f"About URL: {reverse('about')}")
        print(f"Departments URL: {reverse('departments')}")
        print(f"Services URL: {reverse('services')}")
        print(f"Doctors URL: {reverse('doctors')}")
        print(f"Appointment URL: {reverse('appointment')}")
        print(f"Contact URL: {reverse('contact')}")
        
        # Test database connection
        from hospitalmangmentapp.models import Department, Doctor, Service
        print(f"\nDatabase connection test...")
        print(f"Departments count: {Department.objects.count()}")
        print(f"Doctors count: {Doctor.objects.count()}")
        print(f"Services count: {Service.objects.count()}")
        
        # Test template rendering
        from django.template import Context
        from django.template.loader import get_template
        
        print("\nTesting template rendering...")
        template = get_template('index.html')
        context = Context({
            'departments': Department.objects.all()[:3],
            'doctors': Doctor.objects.all()[:3],
            'testimonials': []
        })
        rendered = template.render(context)
        print(f"Template rendered successfully, length: {len(rendered)} characters")
        
        print("\n✅ All tests passed! Application is working correctly.")
        
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    test_app()
