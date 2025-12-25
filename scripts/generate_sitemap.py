#!/usr/bin/env python3
"""Generate sitemap.xml for layananpublik.com"""

import os
from pathlib import Path
from datetime import datetime

BASE_URL = "https://layananpublik.com"
TODAY = datetime.now().strftime("%Y-%m-%d")

def generate_sitemap():
    urls = []
    
    # Find all index.html files
    for html_file in Path('/app').rglob('index.html'):
        # Convert file path to URL
        rel_path = str(html_file.relative_to('/app'))
        
        # Skip if in scripts or assets
        if 'scripts' in rel_path or 'assets' in rel_path:
            continue
            
        # Convert to URL
        if rel_path == 'index.html':
            url = BASE_URL + '/'
            priority = '1.0'
        else:
            url = BASE_URL + '/' + rel_path.replace('/index.html', '/')
            # Set priority based on depth
            depth = url.count('/') - 3
            if depth <= 1:
                priority = '0.9'
            elif depth == 2:
                priority = '0.8'
            else:
                priority = '0.7'
        
        urls.append({'url': url, 'priority': priority})
    
    # Sort URLs
    urls.sort(key=lambda x: x['url'])
    
    # Generate XML
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n'
    xml += '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    
    for item in urls:
        xml += f'''  <url>
    <loc>{item['url']}</loc>
    <lastmod>{TODAY}</lastmod>
    <changefreq>weekly</changefreq>
    <priority>{item['priority']}</priority>
  </url>
'''
    
    xml += '</urlset>\n'
    
    # Write sitemap
    with open('/app/sitemap.xml', 'w') as f:
        f.write(xml)
    
    print(f"✅ Generated sitemap.xml with {len(urls)} URLs")

if __name__ == "__main__":
    generate_sitemap()
