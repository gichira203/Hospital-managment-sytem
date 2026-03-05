#!/usr/bin/env python
import os
import re

# Directory containing templates
templates_dir = 'hospitalmangmentapp/templates'

def fix_template_file(file_path):
    """Universal fix for all template issues"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        original_content = content
        
        # Fix all static tag patterns
        content = re.sub(r'\{% static \'([^\']+)\'\s*%\}', r"{% static '\1' %}", content)
        content = re.sub(r'\{% static \'([^\"]+)\"\s*%\}', r"{% static '\1' %}", content)
        content = re.sub(r'\{% static \'([^\']+)\'\s*%\}', r"{% static '\1' %}", content)
        
        # Fix URL patterns
        content = re.sub(r'\{% url \'([^\']+)\'\s*%\}', r"{% url '\1' %}", content)
        content = re.sub(r'\{% url \'([^\"]+)\"\s*%\}', r"{% url '\1' %}", content)
        
        # Fix mixed quote issues
        content = re.sub(r'href=\'\{% static \'([^\"]+)\"\s*%\}', r'href="{% static \'\1\' %}"', content)
        content = re.sub(r'src=\'\{% static \'([^\"]+)\"\s*%\}', r'src="{% static \'\1\' %}"', content)
        content = re.sub(r'href=\'\{% url \'([^\"]+)\"\s*%\}', r'href="{% url \'\1\' %}"', content)
        
        # Fix JavaScript references
        content = re.sub(r'<script src=\'\{% static \'([^\"]+)\"\s*%\}></script>', r'<script src="{% static \'\1\' %}"></script>', content)
        content = re.sub(r'<script src=\'\{% static \'([^\"]+)\"\s*%\}></script>', r'<script src="{% static \'\1\' %}"></script>', content)
        
        # Fix any remaining quote issues
        content = re.sub(r'\'\s*%\}', r"' %}", content)
        content = re.sub(r'\'\s*%\}', r"' %}", content)
        
        # Write back if changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as file:
                file.write(content)
            print(f"Fixed {file_path}")
            return True
        else:
            print(f"No fixes needed for {file_path}")
            return False
            
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def main():
    """Apply universal fixes to all HTML templates"""
    print("Applying universal fixes to HTML templates...")
    
    fixed_count = 0
    total_count = 0
    
    # Walk through all HTML files
    for root, dirs, files in os.walk(templates_dir):
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                total_count += 1
                if fix_template_file(file_path):
                    fixed_count += 1
    
    print(f"\nFix complete!")
    print(f"Total files processed: {total_count}")
    print(f"Files fixed: {fixed_count}")

if __name__ == "__main__":
    main()
