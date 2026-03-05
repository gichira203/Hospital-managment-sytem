#!/usr/bin/env python
import os
import re

# Directory containing templates
templates_dir = 'hospitalmangmentapp/templates'

def final_fix(file_path):
    """Final fix for quote mixing issues"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        original_content = content
        
        # Fix mixed quotes in static tags
        content = re.sub(r'\{% static \'([^\"]+)\"', r"{% static '\1' %}", content)
        content = re.sub(r'href=\'\{% static \'([^\"]+)\"', r'href="{% static \'\1\' %}"', content)
        content = re.sub(r'src=\'\{% static \'([^\"]+)\"', r'src="{% static \'\1\' %}"', content)
        
        # Fix any remaining quote issues
        content = re.sub(r'\'\{% static \'([^\"]+)\"', r"'{% static '\1' %}\"", content)
        content = re.sub(r'href=\'\{% static \'([^\"]+)\"', r'href="{% static \'\1\' %}"', content)
        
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
    """Apply final fixes to all HTML templates"""
    print("Applying final fixes to HTML templates...")
    
    fixed_count = 0
    total_count = 0
    
    # Walk through all HTML files
    for root, dirs, files in os.walk(templates_dir):
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                total_count += 1
                if final_fix(file_path):
                    fixed_count += 1
    
    print(f"\nFix complete!")
    print(f"Total files processed: {total_count}")
    print(f"Files fixed: {fixed_count}")

if __name__ == "__main__":
    main()
