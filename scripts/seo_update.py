#!/usr/bin/env python3
"""
Script untuk update SEO semua halaman HTML:
- Judul profesional tanpa domain
- Canonical tag
- JSON-LD (Organization, WebSite, BreadcrumbList, WebPage)
- Meta tags SEO
"""

import os
import re
from pathlib import Path

BASE_URL = "https://layananpublik.com"
SITE_NAME = "Portal Layanan Publik Indonesia"

# Mapping untuk judul profesional
def get_professional_title(path, content):
    """Generate judul profesional berdasarkan path"""
    
    # Extract current H1 if exists
    h1_match = re.search(r'<h1[^>]*>([^<]+)</h1>', content)
    current_h1 = h1_match.group(1).strip() if h1_match else ""
    
    # Homepage
    if path == "/" or path == "/index.html":
        return "Portal Layanan Publik Indonesia - Panduan Lengkap Layanan Pemerintah 2024"
    
    # Provinsi index
    if path == "/provinsi/" or path == "/provinsi/index.html":
        return "Daftar 38 Provinsi Indonesia - Panduan Layanan Publik Lengkap"
    
    # Specific provinsi
    if path.startswith("/provinsi/") and path.count("/") >= 2:
        provinsi_slug = path.split("/")[2]
        provinsi_name = provinsi_slug.replace("-", " ").title()
        
        # Special cases
        special_names = {
            "dki-jakarta": "DKI Jakarta",
            "di-yogyakarta": "DI Yogyakarta",
            "papua-barat-daya": "Papua Barat Daya",
            "nusa-tenggara-barat": "Nusa Tenggara Barat",
            "nusa-tenggara-timur": "Nusa Tenggara Timur",
            "kalimantan-barat": "Kalimantan Barat",
            "kalimantan-timur": "Kalimantan Timur",
            "kalimantan-selatan": "Kalimantan Selatan",
            "kalimantan-tengah": "Kalimantan Tengah",
            "kalimantan-utara": "Kalimantan Utara",
            "sulawesi-utara": "Sulawesi Utara",
            "sulawesi-selatan": "Sulawesi Selatan",
            "sulawesi-tengah": "Sulawesi Tengah",
            "sulawesi-tenggara": "Sulawesi Tenggara",
            "sulawesi-barat": "Sulawesi Barat",
            "sumatera-utara": "Sumatera Utara",
            "sumatera-barat": "Sumatera Barat",
            "sumatera-selatan": "Sumatera Selatan",
            "kepulauan-riau": "Kepulauan Riau",
            "bangka-belitung": "Bangka Belitung",
            "jawa-barat": "Jawa Barat",
            "jawa-tengah": "Jawa Tengah",
            "jawa-timur": "Jawa Timur",
            "maluku-utara": "Maluku Utara",
            "papua-barat": "Papua Barat",
            "papua-tengah": "Papua Tengah",
            "papua-pegunungan": "Papua Pegunungan",
            "papua-selatan": "Papua Selatan",
        }
        
        if provinsi_slug in special_names:
            provinsi_name = special_names[provinsi_slug]
        
        return f"Layanan Publik Provinsi {provinsi_name} - Panduan & Alamat Kantor Lengkap"
    
    # Kota index
    if path == "/kota/" or path == "/kota/index.html":
        return "Daftar Kota & Kabupaten Indonesia - Panduan Layanan Publik"
    
    # Specific kota
    if path.startswith("/kota/"):
        parts = path.strip("/").split("/")
        if len(parts) >= 3:
            kota_slug = parts[2]
            provinsi_slug = parts[1]
            kota_name = kota_slug.replace("-", " ").title()
            
            # Special city names
            special_cities = {
                "banda-aceh": "Banda Aceh",
                "deli-serdang": "Deli Serdang",
                "padang-sidempuan": "Padang Sidempuan",
                "pematang-siantar": "Pematang Siantar",
                "tanjung-balai": "Tanjung Balai",
                "tebing-tinggi": "Tebing Tinggi",
                "padang-lawas": "Padang Lawas",
                "padang-lawas-utara": "Padang Lawas Utara",
                "labuhanbatu-selatan": "Labuhanbatu Selatan",
                "labuhanbatu-utara": "Labuhanbatu Utara",
                "mandailing-natal": "Mandailing Natal",
                "serdang-bedagai": "Serdang Bedagai",
                "toba-samosir": "Toba Samosir",
                "tapanuli-selatan": "Tapanuli Selatan",
                "tapanuli-tengah": "Tapanuli Tengah",
                "tapanuli-utara": "Tapanuli Utara",
                "humbang-hasundutan": "Humbang Hasundutan",
                "pakpak-bharat": "Pakpak Bharat",
                "nias-utara": "Nias Utara",
                "nias-selatan": "Nias Selatan",
                "nias-barat": "Nias Barat",
                "batu-bara": "Batu Bara",
                "aceh-barat": "Aceh Barat",
                "aceh-barat-daya": "Aceh Barat Daya",
                "aceh-besar": "Aceh Besar",
                "aceh-jaya": "Aceh Jaya",
                "aceh-selatan": "Aceh Selatan",
                "aceh-singkil": "Aceh Singkil",
                "aceh-tamiang": "Aceh Tamiang",
                "aceh-tengah": "Aceh Tengah",
                "aceh-tenggara": "Aceh Tenggara",
                "aceh-timur": "Aceh Timur",
                "aceh-utara": "Aceh Utara",
                "bener-meriah": "Bener Meriah",
                "gayo-lues": "Gayo Lues",
                "nagan-raya": "Nagan Raya",
                "pidie-jaya": "Pidie Jaya",
            }
            
            if kota_slug in special_cities:
                kota_name = special_cities[kota_slug]
            
            return f"Layanan Publik {kota_name} - Panduan Lengkap & Alamat Kantor"
    
    # Layanan index
    if path == "/layanan/" or path == "/layanan/index.html":
        return "Panduan Layanan Publik Indonesia - KTP, BPJS, SAMSAT & Lainnya"
    
    # Layanan categories
    layanan_titles = {
        "/layanan/identitas/": "Layanan Identitas & Kependudukan - KTP, KK, Akta Kelahiran",
        "/layanan/kesehatan/": "Layanan Kesehatan - BPJS, Puskesmas, Rumah Sakit",
        "/layanan/pajak/": "Layanan Pajak - NPWP, PBB, Pajak Kendaraan",
        "/layanan/kendaraan/": "Layanan Kendaraan - SIM, STNK, SAMSAT, BPKB",
        "/layanan/pendidikan/": "Layanan Pendidikan - NISN, Beasiswa, Ijazah",
        "/layanan/imigrasi/": "Layanan Imigrasi - Paspor, Visa, Dokumen Perjalanan",
        "/layanan/ketenagakerjaan/": "Layanan Ketenagakerjaan - Kartu Kuning, BPJS TK",
        "/layanan/perizinan/": "Layanan Perizinan Usaha - SIUP, NIB, IMB",
        "/layanan/sosial/": "Layanan Bantuan Sosial - PKH, Bansos, Kartu Sembako",
        "/layanan/pertanahan/": "Layanan Pertanahan - Sertifikat Tanah, AJB, BPN",
        "/layanan/hukum/": "Layanan Hukum - SKCK, Notaris, Legalisasi",
        "/layanan/pernikahan/": "Layanan Pernikahan - Akta Nikah, KUA, Perceraian",
    }
    
    for key, title in layanan_titles.items():
        if path.startswith(key):
            return title
    
    # Format dokumen
    if path == "/format-dokumen/" or path == "/format-dokumen/index.html":
        return "Download Template Surat & Format Dokumen Resmi - Gratis"
    
    # Cek & Hitung index
    if path == "/cek-hitung/" or path == "/cek-hitung/index.html":
        return "Tools Online Gratis - Kalkulator Pajak, Cek NIK & Estimasi Biaya"
    
    # Cek & Hitung specific
    cekhitung_titles = {
        "/cek-hitung/cek-nik/": "Cek & Validasi NIK Online - Nomor Induk Kependudukan",
        "/cek-hitung/cek-npwp/": "Cek & Validasi NPWP Online - Nomor Pokok Wajib Pajak",
        "/cek-hitung/cek-bpjs/": "Cek Status BPJS Kesehatan Online - Kepesertaan & Iuran",
        "/cek-hitung/cek-nisn/": "Cek NISN Online - Nomor Induk Siswa Nasional",
        "/cek-hitung/cek-npsn/": "Cek NPSN Sekolah Online - Nomor Pokok Sekolah Nasional",
        "/cek-hitung/cek-plat-nomor/": "Cek Plat Nomor Kendaraan - Asal Daerah & Info Lengkap",
        "/cek-hitung/cek-masa-berlaku-stnk/": "Cek Masa Berlaku STNK Online - Jatuh Tempo & Perpanjangan",
        "/cek-hitung/kalkulator-pph/": "Kalkulator PPh 21 Online - Hitung Pajak Penghasilan",
        "/cek-hitung/kalkulator-pph-final/": "Kalkulator PPh Final UMKM - Pajak 0.5% Omzet",
        "/cek-hitung/kalkulator-pbb/": "Kalkulator PBB Online - Pajak Bumi dan Bangunan",
        "/cek-hitung/kalkulator-ppn/": "Kalkulator PPN Online - Pajak Pertambahan Nilai",
        "/cek-hitung/kalkulator-bphtb/": "Kalkulator BPHTB Online - Bea Perolehan Hak Tanah",
        "/cek-hitung/kalkulator-pajak-motor/": "Kalkulator Pajak Motor Online - PKB Tahunan",
        "/cek-hitung/kalkulator-pajak-mobil/": "Kalkulator Pajak Mobil Online - PKB Tahunan",
        "/cek-hitung/kalkulator-denda-pajak/": "Kalkulator Denda Pajak Kendaraan - Telat Bayar",
        "/cek-hitung/estimasi-biaya-sim/": "Estimasi Biaya SIM - Pembuatan & Perpanjangan",
        "/cek-hitung/estimasi-biaya-paspor/": "Estimasi Biaya Paspor - Pembuatan & Perpanjangan",
        "/cek-hitung/estimasi-biaya-akta/": "Estimasi Biaya Akta - Kelahiran, Kematian, Nikah",
        "/cek-hitung/estimasi-biaya-notaris/": "Estimasi Biaya Notaris - Jasa & Dokumen Legal",
        "/cek-hitung/estimasi-balik-nama/": "Estimasi Biaya Balik Nama Kendaraan - Motor & Mobil",
    }
    
    for key, title in cekhitung_titles.items():
        if path.startswith(key):
            return title
    
    # Tentang
    if path == "/tentang/" or path == "/tentang/index.html":
        return "Tentang Kami - Portal Informasi Layanan Publik Indonesia"
    
    if path.startswith("/tentang/kontak"):
        return "Hubungi Kami - Kontak Portal Layanan Publik Indonesia"
    
    # Default: use H1 if exists
    if current_h1:
        return f"{current_h1} - Panduan Layanan Publik Indonesia"
    
    return "Portal Layanan Publik Indonesia"


def get_breadcrumb_items(path):
    """Generate breadcrumb items untuk JSON-LD"""
    items = [{"name": "Beranda", "url": BASE_URL + "/"}]
    
    if path == "/" or path == "/index.html":
        return items
    
    parts = path.strip("/").split("/")
    current_path = ""
    
    breadcrumb_names = {
        "provinsi": "Provinsi",
        "kota": "Kota",
        "layanan": "Layanan",
        "format-dokumen": "Format Dokumen",
        "cek-hitung": "Cek & Hitung",
        "tentang": "Tentang",
        "identitas": "Identitas & Kependudukan",
        "kesehatan": "Kesehatan",
        "pajak": "Pajak",
        "kendaraan": "Kendaraan",
        "pendidikan": "Pendidikan",
        "imigrasi": "Imigrasi",
        "ketenagakerjaan": "Ketenagakerjaan",
        "perizinan": "Perizinan",
        "sosial": "Bantuan Sosial",
        "pertanahan": "Pertanahan",
        "hukum": "Hukum",
        "pernikahan": "Pernikahan",
        "kontak": "Kontak",
    }
    
    for i, part in enumerate(parts):
        if part == "index.html":
            continue
            
        current_path += f"/{part}"
        
        # Get display name
        if part in breadcrumb_names:
            name = breadcrumb_names[part]
        else:
            name = part.replace("-", " ").title()
        
        is_last = (i == len(parts) - 1) or (i == len(parts) - 2 and parts[-1] == "index.html")
        
        if is_last:
            items.append({"name": name, "url": None})
        else:
            items.append({"name": name, "url": BASE_URL + current_path + "/"})
    
    return items


def generate_json_ld(path, title, description):
    """Generate complete JSON-LD structured data"""
    
    canonical_url = BASE_URL + (path if path.endswith("/") else path + "/")
    if path.endswith("index.html"):
        canonical_url = BASE_URL + path.replace("index.html", "")
    
    breadcrumbs = get_breadcrumb_items(path)
    
    # Organization schema (only on homepage)
    organization_schema = ""
    if path == "/" or path == "/index.html":
        organization_schema = '''
    <script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@type": "Organization",
        "name": "Portal Layanan Publik Indonesia",
        "alternateName": "LayananPublik.com",
        "url": "https://layananpublik.com",
        "logo": "https://layananpublik.com/assets/images/logo.png",
        "description": "Portal informasi layanan publik Indonesia yang menyediakan panduan lengkap dan terpercaya untuk berbagai layanan pemerintah",
        "foundingDate": "2024",
        "sameAs": []
    }
    </script>'''
    
    # WebSite schema (only on homepage)
    website_schema = ""
    if path == "/" or path == "/index.html":
        website_schema = '''
    <script type="application/ld+json">
    {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "Portal Layanan Publik Indonesia",
        "alternateName": "LayananPublik.com",
        "url": "https://layananpublik.com",
        "description": "Portal informasi layanan publik Indonesia - panduan lengkap layanan pemerintah di seluruh provinsi dan kota",
        "potentialAction": {
            "@type": "SearchAction",
            "target": {
                "@type": "EntryPoint",
                "urlTemplate": "https://layananpublik.com/pencarian/?q={search_term_string}"
            },
            "query-input": "required name=search_term_string"
        }
    }
    </script>'''
    
    # BreadcrumbList schema
    breadcrumb_items = []
    for i, item in enumerate(breadcrumbs):
        breadcrumb_item = {
            "@type": "ListItem",
            "position": i + 1,
            "name": item["name"]
        }
        if item["url"]:
            breadcrumb_item["item"] = item["url"]
        breadcrumb_items.append(breadcrumb_item)
    
    breadcrumb_json = str(breadcrumb_items).replace("'", '"').replace("None", "null")
    
    breadcrumb_schema = f'''
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": {breadcrumb_json}
    }}
    </script>'''
    
    # WebPage schema
    webpage_schema = f'''
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": "{title}",
        "description": "{description}",
        "url": "{canonical_url}",
        "isPartOf": {{
            "@type": "WebSite",
            "name": "Portal Layanan Publik Indonesia",
            "url": "https://layananpublik.com"
        }},
        "inLanguage": "id-ID",
        "dateModified": "2024-12-01"
    }}
    </script>'''
    
    return organization_schema + website_schema + breadcrumb_schema + webpage_schema


def get_description(path, content):
    """Get or generate meta description"""
    
    # Try to get existing description
    desc_match = re.search(r'<meta name="description" content="([^"]+)"', content)
    if desc_match:
        existing_desc = desc_match.group(1)
        # Remove domain reference if exists
        existing_desc = existing_desc.replace(" | LayananPublik.com", "").replace(" - LayananPublik.com", "")
        return existing_desc
    
    # Generate based on path
    if path == "/" or path == "/index.html":
        return "Portal informasi layanan publik Indonesia - panduan lengkap untuk mengakses layanan pemerintah di 38 provinsi dan 514 kota/kabupaten"
    
    if "provinsi" in path:
        return "Panduan lengkap layanan publik berdasarkan provinsi di Indonesia - alamat kantor, persyaratan, dan prosedur layanan"
    
    if "kota" in path:
        return "Informasi layanan publik berdasarkan kota dan kabupaten - KTP, BPJS, SAMSAT, dan layanan pemerintah lainnya"
    
    if "layanan" in path:
        return "Panduan lengkap berbagai layanan publik Indonesia - persyaratan, prosedur, biaya, dan lokasi pelayanan"
    
    if "cek-hitung" in path:
        return "Tools dan kalkulator online gratis untuk layanan publik - hitung pajak, validasi NIK, estimasi biaya"
    
    if "format-dokumen" in path:
        return "Download template dan format dokumen administrasi gratis - surat keterangan, permohonan, formulir resmi"
    
    return "Portal informasi layanan publik Indonesia yang menyediakan panduan lengkap dan terpercaya"


def update_html_file(filepath):
    """Update single HTML file with SEO improvements"""
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Get relative path for URL
    rel_path = str(filepath).replace("/app", "")
    if rel_path.endswith("/index.html"):
        canonical_path = rel_path.replace("/index.html", "/")
    else:
        canonical_path = rel_path
    
    # Generate professional title
    new_title = get_professional_title(canonical_path, content)
    
    # Get description
    description = get_description(canonical_path, content)
    
    # Generate canonical URL
    canonical_url = BASE_URL + canonical_path
    
    # Generate JSON-LD
    json_ld = generate_json_ld(canonical_path, new_title, description)
    
    # Update title tag
    content = re.sub(
        r'<title>[^<]+</title>',
        f'<title>{new_title}</title>',
        content
    )
    
    # Update meta description
    content = re.sub(
        r'<meta name="description" content="[^"]*"[^>]*>',
        f'<meta name="description" content="{description}">',
        content
    )
    
    # Remove existing canonical if any
    content = re.sub(r'\s*<link rel="canonical"[^>]*>\s*', '', content)
    
    # Remove existing JSON-LD scripts
    content = re.sub(r'\s*<script type="application/ld\+json">[\s\S]*?</script>\s*', '', content)
    
    # Add canonical and JSON-LD after <head>
    head_insert = f'''
    <link rel="canonical" href="{canonical_url}">
    <meta property="og:title" content="{new_title}">
    <meta property="og:description" content="{description}">
    <meta property="og:url" content="{canonical_url}">
    <meta property="og:type" content="website">
    <meta property="og:site_name" content="Portal Layanan Publik Indonesia">
    <meta property="og:locale" content="id_ID">
    <meta name="twitter:card" content="summary">
    <meta name="twitter:title" content="{new_title}">
    <meta name="twitter:description" content="{description}">
    <meta name="robots" content="index, follow">
    <meta name="googlebot" content="index, follow">{json_ld}'''
    
    # Find position after charset/viewport meta tags
    viewport_match = re.search(r'(<meta name="viewport"[^>]*>)', content)
    if viewport_match:
        insert_pos = viewport_match.end()
        content = content[:insert_pos] + head_insert + content[insert_pos:]
    else:
        # Insert after <head>
        content = content.replace('<head>', '<head>' + head_insert, 1)
    
    # Write updated content
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return new_title


def main():
    """Main function to update all HTML files"""
    
    html_files = list(Path("/app").rglob("*.html"))
    
    print(f"Found {len(html_files)} HTML files to update")
    print("=" * 60)
    
    updated = 0
    for filepath in html_files:
        try:
            new_title = update_html_file(filepath)
            rel_path = str(filepath).replace("/app", "")
            print(f"✅ {rel_path}")
            print(f"   Title: {new_title[:60]}...")
            updated += 1
        except Exception as e:
            print(f"❌ Error updating {filepath}: {e}")
    
    print("=" * 60)
    print(f"Updated {updated}/{len(html_files)} files successfully")


if __name__ == "__main__":
    main()
