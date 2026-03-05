#!/usr/bin/env python
import re

def fix_color_mix(css_file):
    """Replace color-mix functions with compatible alternatives"""
    with open(css_file, 'r') as f:
        content = f.read()
    
    # Replace color-mix with transparent alternatives
    replacements = [
        # Replace color-mix with rgba for transparency
        (r'color-mix\(in srgb, var\(--([^)]+)\), transparent (\d+)%\)', 
         r'rgba(var(--\1), 0.\2)'),
        
        # Replace color-mix with other colors
        (r'color-mix\(in srgb, var\(--([^)]+)\), #([0-9a-fA-F]+) (\d+)%\)', 
         r'var(--\1)'),
        
        # Replace complex color-mix
        (r'color-mix\(in srgb, var\(--([^)]+)\), var\(--([^)]+)\) (\d+)%\)', 
         r'var(--\1)'),
    ]
    
    for pattern, replacement in replacements:
        content = re.sub(pattern, replacement, content)
    
    # Write back to file
    with open(css_file, 'w') as f:
        f.write(content)
    
    print(f"Fixed color-mix functions in {css_file}")

if __name__ == "__main__":
    fix_color_mix('hospitalmangmentapp/static/css/main.css')
