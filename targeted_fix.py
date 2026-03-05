#!/usr/bin/env python
import os
import re

# Directory containing templates
templates_dir = 'hospitalmangmentapp/templates'

def targeted_fix(file_path):
    """Targeted fix for specific pattern issues"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            content = file.read()
        
        original_content = content
        
        # Fix the specific pattern: {% static 'path' %} rel=" %}"attribute"
        content = re.sub(r'\{% static \'([^\']+)\'\s*%\}\s*rel="\s*%\}"([^"]*)"', r"{% static '\1' %}\" rel=\"\2\"", content)
        
        # Fix the specific pattern: {% static 'path' %} rel=' %}'attribute'
        content = re.sub(r"\{% static '([^']+)'%\}\s*rel='\s*%\}'([^']*)'", r"{% static '\1' %}\" rel=\"\2\"", content)
        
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
    """Apply targeted fixes to all HTML templates"""
    print("Applying targeted fixes to HTML templates...")
    
    fixed_count = 0
    total_count = 0
    
    # Walk through all HTML files
    for root, dirs, files in os.walk(templates_dir):
        for file in files:
            if file.endswith('.html'):
                file_path = os.path.join(root, file)
                total_count += 1
                if targeted_fix(file_path):
                    fixed_count += 1
    
    print(f"\nFix complete!")
    print(f"Total files processed: {total_count}")
    print(f"Files fixed: {fixed_count}")

if __name__ == "__main__":
    main()
