#!/usr/bin/env python3
"""
Script untuk update footer di semua halaman HTML dengan desain gov style yang lebih profesional
"""

import os
import re
from pathlib import Path

# Footer CSS baru - Gov Style Professional
NEW_FOOTER_CSS = '''
        /* ========== GOV STYLE FOOTER ========== */
        .site-footer {
            background: linear-gradient(180deg, #0B3C5D 0%, #082a42 100%);
            color: #FFFFFF;
            position: relative;
        }
        
        .footer-top {
            background: rgba(0,0,0,0.15);
            padding: 20px 0;
            border-bottom: 1px solid rgba(255,255,255,0.1);
        }
        
        .footer-top-inner {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 15px;
        }
        
        .footer-brand {
            display: flex;
            align-items: center;
            gap: 15px;
        }
        
        .footer-brand-icon {
            width: 50px;
            height: 50px;
            background: linear-gradient(135deg, #C9A24D 0%, #D4AF61 100%);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 22px;
            font-weight: 700;
            color: #0B3C5D;
        }
        
        .footer-brand-text h3 {
            font-size: 18px;
            font-weight: 700;
            margin: 0 0 2px 0;
        }
        
        .footer-brand-text p {
            font-size: 12px;
            opacity: 0.8;
            margin: 0;
        }
        
        .footer-social {
            display: flex;
            gap: 12px;
        }
        
        .footer-social a {
            width: 40px;
            height: 40px;
            background: rgba(255,255,255,0.1);
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #FFFFFF;
            text-decoration: none;
            font-size: 18px;
            transition: all 0.3s;
        }
        
        .footer-social a:hover {
            background: #C9A24D;
            transform: translateY(-3px);
        }
        
        .footer-main {
            padding: 50px 0 40px;
        }
        
        .footer-grid {
            display: grid;
            grid-template-columns: 2fr 1fr 1fr 1fr 1fr;
            gap: 40px;
        }
        
        .footer-about p {
            font-size: 14px;
            line-height: 1.7;
            opacity: 0.85;
            margin-bottom: 20px;
        }
        
        .footer-stats {
            display: flex;
            gap: 25px;
        }
        
        .footer-stat {
            text-align: center;
        }
        
        .footer-stat-number {
            font-size: 24px;
            font-weight: 700;
            color: #C9A24D;
            display: block;
        }
        
        .footer-stat-label {
            font-size: 11px;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            opacity: 0.7;
        }
        
        .footer-column h4 {
            font-size: 14px;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 1px;
            margin-bottom: 20px;
            color: #C9A24D;
        }
        
        .footer-column ul {
            list-style: none;
            padding: 0;
            margin: 0;
        }
        
        .footer-column li {
            margin-bottom: 12px;
        }
        
        .footer-column a {
            color: rgba(255,255,255,0.8);
            text-decoration: none;
            font-size: 14px;
            transition: all 0.2s;
            display: inline-flex;
            align-items: center;
            gap: 8px;
        }
        
        .footer-column a:hover {
            color: #FFFFFF;
            padding-left: 5px;
        }
        
        .footer-bottom {
            background: rgba(0,0,0,0.2);
            padding: 20px 0;
        }
        
        .footer-bottom-inner {
            display: flex;
            justify-content: space-between;
            align-items: center;
            flex-wrap: wrap;
            gap: 15px;
        }
        
        .footer-copyright {
            font-size: 13px;
            opacity: 0.8;
        }
        
        .footer-legal {
            display: flex;
            gap: 25px;
        }
        
        .footer-legal a {
            color: rgba(255,255,255,0.7);
            text-decoration: none;
            font-size: 13px;
            transition: all 0.2s;
        }
        
        .footer-legal a:hover {
            color: #C9A24D;
        }
        
        .footer-badge {
            display: flex;
            align-items: center;
            gap: 8px;
            background: rgba(255,255,255,0.1);
            padding: 8px 15px;
            border-radius: 6px;
            font-size: 12px;
        }
        
        .footer-badge-icon {
            font-size: 16px;
        }
        
        @media (max-width: 992px) {
            .footer-grid {
                grid-template-columns: 1fr 1fr;
                gap: 30px;
            }
            .footer-about {
                grid-column: span 2;
            }
        }
        
        @media (max-width: 768px) {
            .footer-grid {
                grid-template-columns: 1fr;
            }
            .footer-about {
                grid-column: span 1;
            }
            .footer-top-inner,
            .footer-bottom-inner {
                flex-direction: column;
                text-align: center;
            }
            .footer-stats {
                justify-content: center;
            }
            .footer-legal {
                flex-wrap: wrap;
                justify-content: center;
            }
        }
'''

# Footer HTML baru - Gov Style Professional
NEW_FOOTER_HTML = '''
<footer class="site-footer">
    <!-- Footer Top -->
    <div class="footer-top">
        <div class="container">
            <div class="footer-top-inner">
                <div class="footer-brand">
                    <div class="footer-brand-icon">LP</div>
                    <div class="footer-brand-text">
                        <h3>LayananPublik.com</h3>
                        <p>Portal Informasi Layanan Publik Indonesia</p>
                    </div>
                </div>
                <div class="footer-social">
                    <a href="#" title="Facebook" aria-label="Facebook">📘</a>
                    <a href="#" title="Twitter" aria-label="Twitter">🐦</a>
                    <a href="#" title="Instagram" aria-label="Instagram">📷</a>
                    <a href="#" title="YouTube" aria-label="YouTube">▶️</a>
                </div>
            </div>
        </div>
    </div>
    
    <!-- Footer Main -->
    <div class="footer-main">
        <div class="container">
            <div class="footer-grid">
                <!-- About Column -->
                <div class="footer-about">
                    <p>Portal informasi layanan publik yang menyediakan panduan lengkap untuk mengakses berbagai layanan pemerintah di seluruh Indonesia. Kami berkomitmen membantu masyarakat mendapatkan informasi yang akurat dan terpercaya.</p>
                    <div class="footer-stats">
                        <div class="footer-stat">
                            <span class="footer-stat-number">34</span>
                            <span class="footer-stat-label">Provinsi</span>
                        </div>
                        <div class="footer-stat">
                            <span class="footer-stat-number">514</span>
                            <span class="footer-stat-label">Kota/Kab</span>
                        </div>
                        <div class="footer-stat">
                            <span class="footer-stat-number">100+</span>
                            <span class="footer-stat-label">Layanan</span>
                        </div>
                    </div>
                </div>
                
                <!-- Quick Links -->
                <div class="footer-column">
                    <h4>Navigasi</h4>
                    <ul>
                        <li><a href="/">→ Beranda</a></li>
                        <li><a href="/provinsi/">→ Provinsi</a></li>
                        <li><a href="/kota/">→ Kota</a></li>
                        <li><a href="/layanan/">→ Layanan</a></li>
                        <li><a href="/pencarian/">→ Pencarian</a></li>
                    </ul>
                </div>
                
                <!-- Services -->
                <div class="footer-column">
                    <h4>Layanan</h4>
                    <ul>
                        <li><a href="/layanan/identitas/">→ Kependudukan</a></li>
                        <li><a href="/layanan/kesehatan/">→ Kesehatan</a></li>
                        <li><a href="/layanan/pajak/">→ Perpajakan</a></li>
                        <li><a href="/layanan/kendaraan/">→ Kendaraan</a></li>
                        <li><a href="/layanan/perizinan/">→ Perizinan</a></li>
                    </ul>
                </div>
                
                <!-- Tools -->
                <div class="footer-column">
                    <h4>Tools</h4>
                    <ul>
                        <li><a href="/format-dokumen/">→ Format Dokumen</a></li>
                        <li><a href="/cek-hitung/">→ Cek & Hitung</a></li>
                        <li><a href="/cek-hitung/cek-nik/">→ Cek NIK</a></li>
                        <li><a href="/cek-hitung/hitung-pajak/">→ Hitung Pajak</a></li>
                    </ul>
                </div>
                
                <!-- Info -->
                <div class="footer-column">
                    <h4>Informasi</h4>
                    <ul>
                        <li><a href="/tentang/">→ Tentang Kami</a></li>
                        <li><a href="/tentang/kontak/">→ Hubungi Kami</a></li>
                        <li><a href="/tentang/faq/">→ FAQ</a></li>
                        <li><a href="/sitemap.xml">→ Sitemap</a></li>
                    </ul>
                </div>
            </div>
        </div>
    </div>
    
    <!-- Footer Bottom -->
    <div class="footer-bottom">
        <div class="container">
            <div class="footer-bottom-inner">
                <div class="footer-copyright">
                    © 2024 LayananPublik.com. Hak Cipta Dilindungi.
                </div>
                <div class="footer-legal">
                    <a href="/tentang/disclaimer/">Disclaimer</a>
                    <a href="/tentang/privasi/">Kebijakan Privasi</a>
                    <a href="/tentang/syarat/">Syarat & Ketentuan</a>
                </div>
                <div class="footer-badge">
                    <span class="footer-badge-icon">🇮🇩</span>
                    <span>Untuk Indonesia</span>
                </div>
            </div>
        </div>
    </div>
</footer>
'''

def update_html_file(file_path):
    """Update footer in a single HTML file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Check if file has inline styles (kota pages)
        has_inline_style = '<style>' in content and '</style>' in content
        
        if has_inline_style:
            # Replace old footer CSS with new one
            # Find the position before </style> and insert new CSS
            old_footer_css_patterns = [
                r'\.site-footer\s*\{[^}]+\}',
                r'\.footer-grid\s*\{[^}]+\}',
                r'\.footer-column\s+h3\s*\{[^}]+\}',
                r'\.footer-column\s+ul\s*\{[^}]+\}',
                r'\.footer-column\s+li\s*\{[^}]+\}',
                r'\.footer-column\s+a\s*\{[^}]+\}',
                r'\.footer-column\s+a:hover\s*\{[^}]+\}',
                r'\.footer-bottom\s*\{[^}]+\}',
            ]
            
            for pattern in old_footer_css_patterns:
                content = re.sub(pattern, '', content)
            
            # Add new CSS before </style>
            if NEW_FOOTER_CSS.strip() not in content:
                content = content.replace('</style>', NEW_FOOTER_CSS + '\n    </style>')
        
        # Replace old footer HTML with new one
        # Pattern to match old footer
        old_footer_pattern = r'<footer class="site-footer"[^>]*>.*?</footer>'
        
        if re.search(old_footer_pattern, content, re.DOTALL):
            content = re.sub(old_footer_pattern, NEW_FOOTER_HTML.strip(), content, flags=re.DOTALL)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
    except Exception as e:
        print(f"Error updating {file_path}: {e}")
        return False

def main():
    """Update footer in all HTML files"""
    html_files = list(Path('/app').rglob('*.html'))
    
    # Exclude some directories
    exclude_dirs = ['.git', 'node_modules', '__pycache__']
    html_files = [f for f in html_files if not any(d in str(f) for d in exclude_dirs)]
    
    print(f"🔄 Updating footer in {len(html_files)} HTML files...")
    print("=" * 60)
    
    updated = 0
    failed = 0
    
    for file_path in html_files:
        if update_html_file(file_path):
            updated += 1
            if updated % 50 == 0:
                print(f"✅ Updated {updated} files...")
        else:
            failed += 1
    
    print("=" * 60)
    print(f"✅ Successfully updated: {updated} files")
    if failed > 0:
        print(f"❌ Failed: {failed} files")

if __name__ == "__main__":
    main()
