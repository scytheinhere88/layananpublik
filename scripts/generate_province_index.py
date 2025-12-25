#!/usr/bin/env python3
"""
Script untuk generate halaman index provinsi di folder /kota/{provinsi}/
"""

import os
from pathlib import Path
from datetime import datetime

BASE_URL = "https://layananpublik.com"
CURRENT_DATE = datetime.now().strftime("%Y-%m-%d")

PROVINCES = {
    "aceh": "Aceh",
    "sumatera-utara": "Sumatera Utara",
    "sumatera-barat": "Sumatera Barat",
    "riau": "Riau",
    "kepulauan-riau": "Kepulauan Riau",
    "jambi": "Jambi",
    "sumatera-selatan": "Sumatera Selatan",
    "bangka-belitung": "Bangka Belitung",
    "bengkulu": "Bengkulu",
    "lampung": "Lampung",
    "dki-jakarta": "DKI Jakarta",
    "banten": "Banten",
    "jawa-barat": "Jawa Barat",
    "jawa-tengah": "Jawa Tengah",
    "di-yogyakarta": "DI Yogyakarta",
    "jawa-timur": "Jawa Timur",
    "bali": "Bali",
    "nusa-tenggara-barat": "Nusa Tenggara Barat",
    "nusa-tenggara-timur": "Nusa Tenggara Timur",
    "kalimantan-barat": "Kalimantan Barat",
    "kalimantan-tengah": "Kalimantan Tengah",
    "kalimantan-selatan": "Kalimantan Selatan",
    "kalimantan-timur": "Kalimantan Timur",
    "kalimantan-utara": "Kalimantan Utara",
    "sulawesi-utara": "Sulawesi Utara",
    "sulawesi-tengah": "Sulawesi Tengah",
    "sulawesi-selatan": "Sulawesi Selatan",
    "sulawesi-tenggara": "Sulawesi Tenggara",
    "gorontalo": "Gorontalo",
    "sulawesi-barat": "Sulawesi Barat",
    "maluku": "Maluku",
    "maluku-utara": "Maluku Utara",
    "papua": "Papua",
    "papua-barat": "Papua Barat",
}

def get_cities_in_province(province_slug):
    """Get list of cities in a province folder"""
    province_path = Path(f"/app/kota/{province_slug}")
    cities = []
    if province_path.exists():
        for city_dir in sorted(province_path.iterdir()):
            if city_dir.is_dir():
                city_name = city_dir.name.replace("-", " ").title()
                cities.append({"slug": city_dir.name, "name": city_name})
    return cities

def generate_province_html(province_slug, province_name):
    """Generate HTML content for a province index page"""
    canonical_url = f"{BASE_URL}/kota/{province_slug}/"
    title = f"Daftar Kota & Kabupaten di {province_name} - Layanan Publik"
    description = f"Panduan lengkap layanan publik untuk semua kota dan kabupaten di Provinsi {province_name}"
    
    cities = get_cities_in_province(province_slug)
    
    # Generate city list HTML
    city_list_html = ""
    for city in cities:
        city_list_html += f'''
            <a href="/kota/{province_slug}/{city["slug"]}/" class="city-card">
                <span class="city-icon">🏙️</span>
                <span class="city-name">{city["name"]}</span>
            </a>'''
    
    html = f'''<!DOCTYPE html>
<html lang="id">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link rel="canonical" href="{canonical_url}">
    <meta property="og:title" content="{title}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{canonical_url}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Portal Layanan Publik Indonesia">
    <meta property="og:locale" content="id_ID">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="{title}">
    <meta name="twitter:description" content="{description}">
    <meta name="robots" content="index, follow">
    <meta name="googlebot" content="index, follow">
    
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Kota", "item": "{BASE_URL}/kota/"}},
            {{"@type": "ListItem", "position": 3, "name": "{province_name}"}}
        ]
    }}
    </script>

    <!-- WebPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "{canonical_url}#webpage",
        "name": "{title}",
        "description": "{description}",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "about": {{"@type": "AdministrativeArea", "name": "Provinsi {province_name}"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>

    <!-- AdministrativeArea -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "AdministrativeArea",
        "name": "Provinsi {province_name}",
        "url": "{canonical_url}",
        "containedInPlace": {{
            "@type": "Country",
            "name": "Indonesia"
        }}
    }}
    </script>

    <!-- ItemList for cities -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Daftar Kota dan Kabupaten di {province_name}",
        "numberOfItems": {len(cities)},
        "itemListElement": [
            ''' + ',\n            '.join([f'{{"@type": "ListItem", "position": {i+1}, "name": "{city["name"]}", "url": "{BASE_URL}/kota/{province_slug}/{city["slug"]}/"}}' for i, city in enumerate(cities)]) + f'''
        ]
    }}
    </script>
    
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="keywords" content="{province_slug}, kota {province_slug}, kabupaten {province_slug}, layanan publik {province_slug}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        :root {{
            --primary-blue: #0B3C5D;
            --secondary-blue: #164863;
            --white: #FFFFFF;
            --light-gray: #F2F4F6;
            --text-primary: #1A1A1A;
            --text-secondary: #4A4A4A;
            --border-color: #D1D5DB;
            --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.1);
            --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
        }}
        body {{ font-family: 'Inter', sans-serif; font-size: 16px; line-height: 1.6; color: var(--text-primary); background: var(--white); }}
        .container {{ max-width: 1200px; margin: 0 auto; padding: 0 20px; }}
        .top-bar {{ background: var(--primary-blue); color: var(--white); padding: 8px 0; font-size: 13px; }}
        .top-bar .container {{ display: flex; justify-content: space-between; align-items: center; }}
        .site-header {{ background: var(--white); border-bottom: 3px solid var(--primary-blue); position: sticky; top: 0; z-index: 1000; box-shadow: var(--shadow-sm); }}
        .header-inner {{ display: flex; justify-content: space-between; align-items: center; padding: 15px 0; }}
        .logo {{ display: flex; align-items: center; gap: 12px; text-decoration: none; }}
        .logo-icon {{ width: 50px; height: 50px; background: linear-gradient(135deg, var(--primary-blue), var(--secondary-blue)); border-radius: 8px; display: flex; align-items: center; justify-content: center; font-size: 24px; color: var(--white); font-weight: 700; }}
        .site-name {{ font-size: 22px; font-weight: 700; color: var(--primary-blue); }}
        .site-tagline {{ font-size: 11px; color: var(--text-secondary); font-weight: 500; text-transform: uppercase; letter-spacing: 0.5px; }}
        .main-navigation ul {{ display: flex; list-style: none; gap: 5px; }}
        .main-navigation a {{ color: var(--text-primary); text-decoration: none; padding: 12px 20px; border-radius: 6px; font-weight: 500; font-size: 15px; transition: all 0.2s; }}
        .main-navigation a:hover {{ background: var(--light-gray); color: var(--primary-blue); }}
        .main-navigation .nav-active {{ background: var(--primary-blue); color: var(--white); }}
        .breadcrumb {{ background: var(--light-gray); padding: 15px 0; border-bottom: 1px solid var(--border-color); }}
        .breadcrumb-nav {{ display: flex; align-items: center; gap: 10px; font-size: 14px; }}
        .breadcrumb-nav a {{ color: var(--primary-blue); text-decoration: none; }}
        .province-hero {{ background: linear-gradient(135deg, var(--primary-blue), var(--secondary-blue)); color: var(--white); padding: 50px 0; text-align: center; }}
        .province-hero h1 {{ font-size: 42px; font-weight: 700; margin-bottom: 10px; }}
        .province-hero p {{ font-size: 18px; opacity: 0.95; }}
        .cities-section {{ padding: 60px 0; }}
        .section-title {{ font-size: 28px; font-weight: 700; text-align: center; margin-bottom: 40px; color: var(--primary-blue); }}
        .cities-grid {{ display: grid; grid-template-columns: repeat(auto-fill, minmax(220px, 1fr)); gap: 20px; }}
        .city-card {{ display: flex; align-items: center; gap: 12px; background: var(--light-gray); border: 2px solid var(--border-color); border-radius: 10px; padding: 18px 20px; text-decoration: none; color: var(--text-primary); transition: all 0.2s; }}
        .city-card:hover {{ border-color: var(--primary-blue); background: var(--white); box-shadow: var(--shadow-md); transform: translateY(-2px); }}
        .city-icon {{ font-size: 24px; }}
        .city-name {{ font-weight: 600; font-size: 15px; }}
        .site-footer {{ background: var(--primary-blue); color: var(--white); padding: 40px 0 20px; margin-top: 60px; }}
        .footer-bottom {{ text-align: center; font-size: 14px; opacity: 0.9; }}
        @media (max-width: 768px) {{
            .province-hero h1 {{ font-size: 28px; }}
            .cities-grid {{ grid-template-columns: repeat(2, 1fr); }}
            .main-navigation {{ display: none; }}
        }}
    </style>
</head>
<body>

<div class="top-bar">
    <div class="container">
        <div>🇮🇩 Portal Informasi Layanan Publik Indonesia</div>
        <div>Portal Independen - Bukan Situs Resmi Pemerintah</div>
    </div>
</div>

<header class="site-header">
    <div class="container">
        <div class="header-inner">
            <a href="/" class="logo">
                <div class="logo-icon">LP</div>
                <div>
                    <div class="site-name">LayananPublik.com</div>
                    <div class="site-tagline">Portal Layanan Publik</div>
                </div>
            </a>
            <nav class="main-navigation">
                <ul>
                    <li><a href="/">Beranda</a></li>
                    <li><a href="/provinsi/">Provinsi</a></li>
                    <li><a href="/kota/" class="nav-active">Kota</a></li>
                    <li><a href="/layanan/">Layanan</a></li>
                    <li><a href="/format-dokumen/">Format Dokumen</a></li>
                    <li><a href="/cek-hitung/">Cek & Hitung</a></li>
                    <li><a href="/tentang/">Tentang</a></li>
                </ul>
            </nav>
        </div>
    </div>
</header>

<div class="breadcrumb">
    <div class="container">
        <nav class="breadcrumb-nav">
            <a href="/">🏠 Beranda</a>
            <span>›</span>
            <a href="/kota/">Kota</a>
            <span>›</span>
            <span>{province_name}</span>
        </nav>
    </div>
</div>

<section class="province-hero">
    <div class="container">
        <h1>🗺️ Provinsi {province_name}</h1>
        <p>Daftar {len(cities)} Kota dan Kabupaten</p>
    </div>
</section>

<section class="cities-section">
    <div class="container">
        <h2 class="section-title">Pilih Kota/Kabupaten</h2>
        <div class="cities-grid">{city_list_html}
        </div>
    </div>
</section>

<footer class="site-footer">
    <div class="container">
        <div class="footer-bottom">
            <p>&copy; 2024 LayananPublik.com - Portal Informasi Layanan Publik Indonesia</p>
        </div>
    </div>
</footer>

</body>
</html>'''
    
    return html


def main():
    created = 0
    print(f"🔄 Generating {len(PROVINCES)} province index pages...")
    print("=" * 60)
    
    for province_slug, province_name in PROVINCES.items():
        file_path = Path(f"/app/kota/{province_slug}/index.html")
        
        if file_path.exists():
            print(f"⏭️  Skip (exists): /kota/{province_slug}/")
            continue
        
        html_content = generate_province_html(province_slug, province_name)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ Created: /kota/{province_slug}/index.html")
        created += 1
    
    print("=" * 60)
    print(f"✅ Created: {created} new province index pages")


if __name__ == "__main__":
    main()
