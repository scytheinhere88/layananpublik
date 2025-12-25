#!/usr/bin/env python3
"""
Script untuk update logo di semua halaman HTML
Ganti dari box icon "LP" menjadi img src
"""

import os
import re
from pathlib import Path

# Old logo patterns
OLD_LOGO_PATTERNS = [
    r'<div class="logo-icon">LP</div>',
    r'<div class="logo-icon">\s*LP\s*</div>',
]

# New logo HTML
NEW_LOGO_HTML = '<img src="/assets/images/logo.png" alt="LayananPublik.com" class="logo-img">'

# Old footer brand icon patterns
OLD_FOOTER_PATTERNS = [
    r'<div class="footer-brand-icon">LP</div>',
    r'<div class="footer-brand-icon">\s*LP\s*</div>',
]

# New footer logo HTML
NEW_FOOTER_LOGO = '<img src="/assets/images/logo.png" alt="LayananPublik.com" class="footer-logo-img">'

# CSS untuk logo baru (untuk file dengan inline styles)
NEW_LOGO_CSS = '''
        .logo-img {
            width: 80px;
            height: auto;
            max-height: 80px;
            object-fit: contain;
        }
        
        .footer-logo-img {
            width: 60px;
            height: auto;
            max-height: 60px;
            object-fit: contain;
        }
'''

# Old CSS patterns to remove
OLD_CSS_PATTERNS = [
    r'\.logo-icon\s*\{[^}]+\}',
    r'\.footer-brand-icon\s*\{[^}]+\}',
]

def update_html_file(file_path):
    """Update logo in a single HTML file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        original_content = content
        
        # Replace header logo
        for pattern in OLD_LOGO_PATTERNS:
            content = re.sub(pattern, NEW_LOGO_HTML, content, flags=re.MULTILINE)
        
        # Replace footer logo
        for pattern in OLD_FOOTER_PATTERNS:
            content = re.sub(pattern, NEW_FOOTER_LOGO, content, flags=re.MULTILINE)
        
        # Check if file has inline styles
        has_inline_style = '<style>' in content and '</style>' in content
        
        if has_inline_style:
            # Remove old logo CSS
            for pattern in OLD_CSS_PATTERNS:
                content = re.sub(pattern, '', content)
            
            # Add new logo CSS if not already present
            if '.logo-img' not in content:
                content = content.replace('</style>', NEW_LOGO_CSS + '\n    </style>')
        
        # Only write if content changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        return False
        
    except Exception as e:
        print(f"Error updating {file_path}: {e}")
        return False

def main():
    """Update logo in all HTML files"""
    html_files = list(Path('/app').rglob('*.html'))
    
    # Exclude some directories
    exclude_dirs = ['.git', 'node_modules', '__pycache__']
    html_files = [f for f in html_files if not any(d in str(f) for d in exclude_dirs)]
    
    print(f"🔄 Updating logo in {len(html_files)} HTML files...")
    print("=" * 60)
    
    updated = 0
    
    for file_path in html_files:
        if update_html_file(file_path):
            updated += 1
            if updated % 100 == 0:
                print(f"✅ Updated {updated} files...")
    
    print("=" * 60)
    print(f"✅ Successfully updated: {updated} files")

if __name__ == "__main__":
    main()
