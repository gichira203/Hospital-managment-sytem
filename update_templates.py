#!/usr/bin/env python
import os
import re

# Directory containing templates
templates_dir = 'hospitalmangmentapp/templates'

# Patterns to replace
replacements = [
    # Add static load tag at the beginning
    (r'^<!DOCTYPE html>', '{% load static %}\n<!DOCTYPE html>'),
    
    # CSS and static file replacements
    (r'href="assets/img/', 'href="{% static \'img/'),
    (r'href="assets/vendor/', 'href="{% static \'vendor/'),
    (r'href="assets/css/', 'href="{% static \'css/'),
    (r'src="assets/img/', 'src="{% static \'img/'),
    (r'src="assets/vendor/', 'src="{% static \'vendor/'),
    (r'src="assets/js/', 'src="{% static \'js/'),
    
    # URL replacements for navigation
    (r'href="index.html"', 'href="{% url \'index\' %}"'),
    (r'href="about.html"', 'href="{% url \'about\' %}"'),
    (r'href="appointment.html"', 'href="{% url \'appointment\' %}"'),
    (r'href="contact.html"', 'href="{% url \'contact\' %}"'),
    (r'href="departments.html"', 'href="{% url \'departments\' %}"'),
    (r'href="department-details.html"', 'href="{% url \'department_details\' %}"'),
    (r'href="doctors.html"', 'href="{% url \'doctors\' %}"'),
    (r'href="faq.html"', 'href="{% url \'faq\' %}"'),
    (r'href="gallery.html"', 'href="{% url \'gallery\' %}"'),
    (r'href="service-details.html"', 'href="{% url \'service_details\' %}"'),
    (r'href="services.html"', 'href="{% url \'services\' %}"'),
    (r'href="starter-page.html"', 'href="{% url \'starter_page\' %}"'),
    (r'href="testimonials.html"', 'href="{% url \'testimonials\' %}"'),
    (r'href="terms.html"', 'href="{% url \'terms\' %}"'),
    (r'href="privacy.html"', 'href="{% url \'privacy\' %}"'),
]

def update_template_file(file_path):
    """Update a single template file with Django template tags"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Skip if already has static load tag
        if '{% load static %}' in content:
            print(f"Skipping {file_path} - already updated")
            return False
        
        original_content = content
        
        # Apply all replacements
        for pattern, replacement in replacements:
            content = re.sub(pattern, replacement, content, flags=re.MULTILINE)
        
        # Write back if changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            print(f"Updated {file_path}")
            return True
        else:
            print(f"No changes needed for {file_path}")
            return False
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def main():
    """Update all HTML templates"""
    print("Updating HTML templates with Django static tags and URLs...")
    
    updated_count = 0
    total_count = 0
    
    # Walk through all HTML files
    for root, dirs, files in os.walk(templates_dir):
        for file in files:
            if file.endswith('.html') and file != 'index.html' and file != 'about.html':  # Skip already updated files
                file_path = os.path.join(root, file)
                total_count += 1
                if update_template_file(file_path):
                    updated_count += 1
    
    print(f"\nUpdate complete!")
    print(f"Total files processed: {total_count}")
    print(f"Files updated: {updated_count}")

if __name__ == "__main__":
    main()
