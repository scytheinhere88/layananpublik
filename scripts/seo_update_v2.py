#!/usr/bin/env python3
"""
Script untuk update SEO v2 - JSON-LD lebih lengkap dan profesional
- Organization dengan contactPoint
- WebSite dengan SiteNavigationElement
- ItemList untuk halaman daftar
- GovernmentService untuk layanan
- FAQPage untuk halaman FAQ
- HowTo untuk panduan
- Place/AdministrativeArea untuk provinsi/kota
- SoftwareApplication untuk tools
"""

import os
import re
import json
from pathlib import Path
from datetime import datetime

BASE_URL = "https://layananpublik.com"
SITE_NAME = "Portal Layanan Publik Indonesia"
CURRENT_DATE = datetime.now().strftime("%Y-%m-%d")

def generate_homepage_jsonld():
    """Generate JSON-LD lengkap untuk homepage"""
    return f'''
    <!-- Organization Schema -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": "{BASE_URL}/#organization",
        "name": "Portal Layanan Publik Indonesia",
        "alternateName": ["LayananPublik.com", "Layanan Publik", "Portal Layanan Publik"],
        "url": "{BASE_URL}",
        "logo": {{
            "@type": "ImageObject",
            "url": "{BASE_URL}/assets/images/logo.png",
            "width": 512,
            "height": 512
        }},
        "description": "Portal informasi layanan publik Indonesia yang menyediakan panduan lengkap dan terpercaya untuk berbagai layanan pemerintah di seluruh provinsi dan kota",
        "foundingDate": "2024",
        "areaServed": {{
            "@type": "Country",
            "name": "Indonesia"
        }},
        "serviceType": "Informasi Layanan Publik",
        "contactPoint": {{
            "@type": "ContactPoint",
            "contactType": "customer service",
            "email": "info@layananpublik.com",
            "availableLanguage": ["Indonesian", "id"]
        }},
        "sameAs": []
    }}
    </script>

    <!-- WebSite Schema with SearchAction -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebSite",
        "@id": "{BASE_URL}/#website",
        "name": "Portal Layanan Publik Indonesia",
        "alternateName": "LayananPublik.com",
        "url": "{BASE_URL}",
        "description": "Portal informasi layanan publik Indonesia - panduan lengkap layanan pemerintah di 38 provinsi dan 514 kota/kabupaten",
        "publisher": {{
            "@id": "{BASE_URL}/#organization"
        }},
        "inLanguage": "id-ID",
        "potentialAction": {{
            "@type": "SearchAction",
            "target": {{
                "@type": "EntryPoint",
                "urlTemplate": "{BASE_URL}/pencarian/?q={{search_term_string}}"
            }},
            "query-input": "required name=search_term_string"
        }}
    }}
    </script>

    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{
                "@type": "ListItem",
                "position": 1,
                "name": "Beranda",
                "item": "{BASE_URL}/"
            }}
        ]
    }}
    </script>

    <!-- WebPage Schema -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "{BASE_URL}/#webpage",
        "name": "Portal Layanan Publik Indonesia - Panduan Lengkap Layanan Pemerintah 2024",
        "description": "Portal informasi layanan publik Indonesia - panduan lengkap layanan pemerintah di seluruh provinsi dan kota. Informasi KTP, BPJS, SAMSAT, NPWP, dan 70+ layanan lainnya.",
        "url": "{BASE_URL}/",
        "isPartOf": {{
            "@id": "{BASE_URL}/#website"
        }},
        "about": {{
            "@id": "{BASE_URL}/#organization"
        }},
        "primaryImageOfPage": {{
            "@type": "ImageObject",
            "url": "{BASE_URL}/assets/images/og-image.png"
        }},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>

    <!-- ItemList - Main Services -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "Kategori Layanan Publik Indonesia",
        "description": "Daftar kategori layanan publik yang tersedia di Indonesia",
        "numberOfItems": 13,
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Layanan Identitas & Kependudukan", "url": "{BASE_URL}/layanan/identitas/"}},
            {{"@type": "ListItem", "position": 2, "name": "Layanan Kesehatan", "url": "{BASE_URL}/layanan/kesehatan/"}},
            {{"@type": "ListItem", "position": 3, "name": "Layanan Pajak", "url": "{BASE_URL}/layanan/pajak/"}},
            {{"@type": "ListItem", "position": 4, "name": "Layanan Kendaraan", "url": "{BASE_URL}/layanan/kendaraan/"}},
            {{"@type": "ListItem", "position": 5, "name": "Layanan Pendidikan", "url": "{BASE_URL}/layanan/pendidikan/"}},
            {{"@type": "ListItem", "position": 6, "name": "Layanan Imigrasi", "url": "{BASE_URL}/layanan/imigrasi/"}},
            {{"@type": "ListItem", "position": 7, "name": "Layanan Ketenagakerjaan", "url": "{BASE_URL}/layanan/ketenagakerjaan/"}},
            {{"@type": "ListItem", "position": 8, "name": "Layanan Perizinan", "url": "{BASE_URL}/layanan/perizinan/"}},
            {{"@type": "ListItem", "position": 9, "name": "Layanan Sosial", "url": "{BASE_URL}/layanan/sosial/"}},
            {{"@type": "ListItem", "position": 10, "name": "Layanan Pertanahan", "url": "{BASE_URL}/layanan/pertanahan/"}},
            {{"@type": "ListItem", "position": 11, "name": "Layanan Hukum", "url": "{BASE_URL}/layanan/hukum/"}},
            {{"@type": "ListItem", "position": 12, "name": "Layanan Pernikahan", "url": "{BASE_URL}/layanan/pernikahan/"}},
            {{"@type": "ListItem", "position": 13, "name": "Format Dokumen", "url": "{BASE_URL}/format-dokumen/"}}
        ]
    }}
    </script>

    <!-- SiteNavigationElement -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "SiteNavigationElement",
        "name": "Menu Utama",
        "hasPart": [
            {{"@type": "WebPage", "name": "Beranda", "url": "{BASE_URL}/"}},
            {{"@type": "WebPage", "name": "Provinsi", "url": "{BASE_URL}/provinsi/"}},
            {{"@type": "WebPage", "name": "Kota", "url": "{BASE_URL}/kota/"}},
            {{"@type": "WebPage", "name": "Layanan", "url": "{BASE_URL}/layanan/"}},
            {{"@type": "WebPage", "name": "Format Dokumen", "url": "{BASE_URL}/format-dokumen/"}},
            {{"@type": "WebPage", "name": "Cek & Hitung", "url": "{BASE_URL}/cek-hitung/"}},
            {{"@type": "WebPage", "name": "Tentang", "url": "{BASE_URL}/tentang/"}}
        ]
    }}
    </script>'''


def generate_provinsi_jsonld(provinsi_name, provinsi_slug, kabkota_count=0):
    """Generate JSON-LD untuk halaman provinsi"""
    canonical_url = f"{BASE_URL}/provinsi/{provinsi_slug}/"
    
    return f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Provinsi", "item": "{BASE_URL}/provinsi/"}},
            {{"@type": "ListItem", "position": 3, "name": "{provinsi_name}"}}
        ]
    }}
    </script>

    <!-- WebPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "{canonical_url}#webpage",
        "name": "Layanan Publik Provinsi {provinsi_name} - Panduan & Alamat Kantor Lengkap",
        "description": "Panduan lengkap layanan publik di Provinsi {provinsi_name} - informasi kantor pemerintahan, persyaratan, dan prosedur layanan",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "about": {{"@type": "AdministrativeArea", "name": "Provinsi {provinsi_name}"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>

    <!-- AdministrativeArea/Place -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "AdministrativeArea",
        "name": "Provinsi {provinsi_name}",
        "alternateName": "{provinsi_name}",
        "url": "{canonical_url}",
        "containedInPlace": {{
            "@type": "Country",
            "name": "Indonesia"
        }},
        "geo": {{
            "@type": "GeoCoordinates",
            "addressCountry": "ID"
        }}
    }}
    </script>

    <!-- GovernmentOrganization -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "GovernmentOrganization",
        "name": "Pemerintah Provinsi {provinsi_name}",
        "alternateName": "Pemprov {provinsi_name}",
        "areaServed": {{
            "@type": "AdministrativeArea",
            "name": "Provinsi {provinsi_name}"
        }},
        "serviceType": ["Layanan Kependudukan", "Layanan Kesehatan", "Layanan Pajak", "Layanan Perizinan"]
    }}
    </script>'''


def generate_kota_jsonld(kota_name, provinsi_name, kota_slug, provinsi_slug):
    """Generate JSON-LD untuk halaman kota/kabupaten"""
    canonical_url = f"{BASE_URL}/kota/{provinsi_slug}/{kota_slug}/"
    
    return f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Kota", "item": "{BASE_URL}/kota/"}},
            {{"@type": "ListItem", "position": 3, "name": "{provinsi_name.title()}", "item": "{BASE_URL}/kota/{provinsi_slug}/"}},
            {{"@type": "ListItem", "position": 4, "name": "{kota_name}"}}
        ]
    }}
    </script>

    <!-- WebPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "{canonical_url}#webpage",
        "name": "Layanan Publik {kota_name} - Panduan Lengkap & Alamat Kantor",
        "description": "Panduan lengkap layanan publik di {kota_name}, {provinsi_name.title()} - KTP, BPJS, SAMSAT, dan layanan pemerintah lainnya",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "about": {{"@type": "City", "name": "{kota_name}"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>

    <!-- City/Place -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "City",
        "name": "{kota_name}",
        "url": "{canonical_url}",
        "containedInPlace": {{
            "@type": "AdministrativeArea",
            "name": "Provinsi {provinsi_name.title()}"
        }},
        "geo": {{
            "@type": "GeoCoordinates",
            "addressCountry": "ID"
        }}
    }}
    </script>

    <!-- GovernmentOrganization -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "GovernmentOrganization",
        "name": "Pemerintah Kota/Kabupaten {kota_name}",
        "areaServed": {{
            "@type": "City",
            "name": "{kota_name}"
        }},
        "containedInPlace": {{"@type": "AdministrativeArea", "name": "Provinsi {provinsi_name.title()}"}},
        "serviceType": ["Layanan Kependudukan", "Layanan Kesehatan", "Layanan Pajak", "SAMSAT", "Perizinan"]
    }}
    </script>'''


def generate_layanan_jsonld(layanan_name, layanan_slug, description, services_list):
    """Generate JSON-LD untuk halaman kategori layanan"""
    canonical_url = f"{BASE_URL}/layanan/{layanan_slug}/"
    
    # Generate ItemList for services
    item_list = []
    for i, service in enumerate(services_list, 1):
        item_list.append(f'{{"@type": "ListItem", "position": {i}, "name": "{service}"}}')
    
    items_json = ", ".join(item_list)
    
    return f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Layanan", "item": "{BASE_URL}/layanan/"}},
            {{"@type": "ListItem", "position": 3, "name": "{layanan_name}"}}
        ]
    }}
    </script>

    <!-- WebPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "{canonical_url}#webpage",
        "name": "{layanan_name}",
        "description": "{description}",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}",
        "mainEntity": {{"@id": "{canonical_url}#itemlist"}}
    }}
    </script>

    <!-- GovernmentService -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "GovernmentService",
        "name": "{layanan_name}",
        "description": "{description}",
        "serviceType": "{layanan_name}",
        "provider": {{
            "@type": "GovernmentOrganization",
            "name": "Pemerintah Republik Indonesia"
        }},
        "areaServed": {{
            "@type": "Country",
            "name": "Indonesia"
        }},
        "availableChannel": {{
            "@type": "ServiceChannel",
            "serviceLocation": {{
                "@type": "Place",
                "name": "Kantor Pelayanan Terpadu"
            }}
        }}
    }}
    </script>

    <!-- ItemList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "ItemList",
        "@id": "{canonical_url}#itemlist",
        "name": "Daftar {layanan_name}",
        "description": "Layanan yang tersedia dalam kategori {layanan_name}",
        "numberOfItems": {len(services_list)},
        "itemListElement": [{items_json}]
    }}
    </script>'''


def generate_tool_jsonld(tool_name, tool_slug, description, category):
    """Generate JSON-LD untuk halaman tools/kalkulator"""
    canonical_url = f"{BASE_URL}/cek-hitung/{tool_slug}/"
    
    return f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Cek & Hitung", "item": "{BASE_URL}/cek-hitung/"}},
            {{"@type": "ListItem", "position": 3, "name": "{tool_name}"}}
        ]
    }}
    </script>

    <!-- WebPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "@id": "{canonical_url}#webpage",
        "name": "{tool_name}",
        "description": "{description}",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>

    <!-- SoftwareApplication -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": "{tool_name}",
        "description": "{description}",
        "url": "{canonical_url}",
        "applicationCategory": "{category}",
        "operatingSystem": "Web Browser",
        "offers": {{
            "@type": "Offer",
            "price": "0",
            "priceCurrency": "IDR"
        }},
        "featureList": ["Gratis", "Tanpa Registrasi", "Hasil Instan", "Akurat"],
        "provider": {{
            "@id": "{BASE_URL}/#organization"
        }}
    }}
    </script>

    <!-- HowTo -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "HowTo",
        "name": "Cara Menggunakan {tool_name}",
        "description": "Panduan langkah demi langkah menggunakan {tool_name}",
        "step": [
            {{"@type": "HowToStep", "position": 1, "name": "Buka Halaman", "text": "Buka halaman {tool_name} di browser Anda"}},
            {{"@type": "HowToStep", "position": 2, "name": "Masukkan Data", "text": "Masukkan data yang diperlukan pada form yang tersedia"}},
            {{"@type": "HowToStep", "position": 3, "name": "Klik Tombol", "text": "Klik tombol untuk memproses data"}},
            {{"@type": "HowToStep", "position": 4, "name": "Lihat Hasil", "text": "Lihat hasil perhitungan atau validasi yang ditampilkan"}}
        ],
        "totalTime": "PT1M"
    }}
    </script>'''


def generate_tentang_jsonld():
    """Generate JSON-LD untuk halaman Tentang"""
    canonical_url = f"{BASE_URL}/tentang/"
    
    return f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Tentang Kami"}}
        ]
    }}
    </script>

    <!-- AboutPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "AboutPage",
        "@id": "{canonical_url}#webpage",
        "name": "Tentang Kami - Portal Informasi Layanan Publik Indonesia",
        "description": "Tentang Portal Layanan Publik Indonesia - visi, misi, dan informasi lengkap tentang portal informasi layanan pemerintah",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "about": {{"@id": "{BASE_URL}/#organization"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>

    <!-- Organization (detailed) -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "Organization",
        "@id": "{BASE_URL}/#organization",
        "name": "Portal Layanan Publik Indonesia",
        "alternateName": "LayananPublik.com",
        "url": "{BASE_URL}",
        "logo": "{BASE_URL}/assets/images/logo.png",
        "description": "Portal informasi layanan publik Indonesia yang menyediakan panduan lengkap dan terpercaya untuk berbagai layanan pemerintah",
        "foundingDate": "2024",
        "areaServed": {{"@type": "Country", "name": "Indonesia"}},
        "knowsAbout": ["Layanan Publik Indonesia", "KTP", "BPJS", "SAMSAT", "NPWP", "Paspor", "Perizinan"],
        "slogan": "Panduan Lengkap Layanan Publik Indonesia",
        "contactPoint": {{
            "@type": "ContactPoint",
            "contactType": "customer service",
            "email": "info@layananpublik.com",
            "availableLanguage": "Indonesian"
        }}
    }}
    </script>

    <!-- FAQPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "mainEntity": [
            {{
                "@type": "Question",
                "name": "Apakah LayananPublik.com adalah website resmi pemerintah?",
                "acceptedAnswer": {{
                    "@type": "Answer",
                    "text": "Tidak. LayananPublik.com adalah portal informasi independen yang menyediakan panduan tentang layanan publik. Kami tidak berafiliasi dengan instansi pemerintah manapun."
                }}
            }},
            {{
                "@type": "Question",
                "name": "Apakah semua informasi di website ini gratis?",
                "acceptedAnswer": {{
                    "@type": "Answer",
                    "text": "Ya, 100% gratis. Semua panduan, template dokumen, dan tools dapat diakses dan digunakan tanpa biaya apapun."
                }}
            }},
            {{
                "@type": "Question",
                "name": "Apakah saya bisa mengurus dokumen melalui website ini?",
                "acceptedAnswer": {{
                    "@type": "Answer",
                    "text": "Tidak. Kami hanya menyediakan informasi dan panduan. Untuk pengurusan dokumen resmi, Anda harus mengunjungi instansi pemerintah terkait."
                }}
            }},
            {{
                "@type": "Question",
                "name": "Bagaimana cara memastikan informasi yang akurat?",
                "acceptedAnswer": {{
                    "@type": "Answer",
                    "text": "Kami selalu berusaha menyajikan informasi yang akurat, namun kami menyarankan Anda untuk selalu konfirmasi ke instansi resmi terkait untuk informasi terbaru."
                }}
            }}
        ]
    }}
    </script>'''


def generate_index_page_jsonld(page_type, title, description, canonical_url, items=[]):
    """Generate JSON-LD untuk halaman index (provinsi, kota, layanan)"""
    
    breadcrumb_name = {
        "provinsi": "Provinsi",
        "kota": "Kota",
        "layanan": "Layanan",
        "cek-hitung": "Cek & Hitung",
        "format-dokumen": "Format Dokumen"
    }.get(page_type, page_type.title())
    
    # Generate ItemList if items provided
    item_list_json = ""
    if items:
        item_elements = []
        for i, item in enumerate(items, 1):
            item_elements.append(f'{{"@type": "ListItem", "position": {i}, "name": "{item["name"]}", "url": "{item["url"]}"}}')
        items_str = ", ".join(item_elements)
        item_list_json = f'''
    <!-- ItemList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "ItemList",
        "name": "{title}",
        "description": "{description}",
        "numberOfItems": {len(items)},
        "itemListElement": [{items_str}]
    }}
    </script>'''
    
    return f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "{breadcrumb_name}"}}
        ]
    }}
    </script>

    <!-- CollectionPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "CollectionPage",
        "@id": "{canonical_url}#webpage",
        "name": "{title}",
        "description": "{description}",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "inLanguage": "id-ID",
        "datePublished": "2024-01-01",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>{item_list_json}'''


# Data mapping
LAYANAN_DATA = {
    "identitas": {
        "name": "Layanan Identitas & Kependudukan",
        "description": "Panduan lengkap layanan identitas dan kependudukan Indonesia - KTP, KK, Akta Kelahiran, Akta Nikah, dan dokumen kependudukan lainnya",
        "services": ["KTP Elektronik (e-KTP)", "Kartu Keluarga (KK)", "Akta Kelahiran", "Akta Kematian", "Surat Keterangan Pindah", "Surat Keterangan Domisili", "Perubahan Data KTP/KK", "Kartu Identitas Anak (KIA)"]
    },
    "kesehatan": {
        "name": "Layanan Kesehatan",
        "description": "Panduan lengkap layanan kesehatan Indonesia - BPJS Kesehatan, Puskesmas, Rumah Sakit, dan layanan kesehatan lainnya",
        "services": ["BPJS Kesehatan", "Kartu Indonesia Sehat", "Puskesmas", "Rumah Sakit", "Vaksinasi", "Rujukan Medis"]
    },
    "pajak": {
        "name": "Layanan Pajak",
        "description": "Panduan lengkap layanan pajak Indonesia - NPWP, PBB, Pajak Kendaraan, dan perpajakan lainnya",
        "services": ["NPWP", "Pajak Penghasilan (PPh)", "PBB", "Pajak Kendaraan Bermotor", "e-Filing", "e-Billing"]
    },
    "kendaraan": {
        "name": "Layanan Kendaraan",
        "description": "Panduan lengkap layanan kendaraan bermotor Indonesia - SIM, STNK, SAMSAT, BPKB",
        "services": ["SIM A/B/C", "STNK", "BPKB", "Balik Nama Kendaraan", "Mutasi Kendaraan", "Pajak Kendaraan"]
    },
    "pendidikan": {
        "name": "Layanan Pendidikan",
        "description": "Panduan lengkap layanan pendidikan Indonesia - NISN, Beasiswa, Ijazah, legalisasi",
        "services": ["NISN", "Beasiswa", "Legalisasi Ijazah", "KIP Kuliah", "NPSN", "Sertifikasi Guru"]
    },
    "imigrasi": {
        "name": "Layanan Imigrasi",
        "description": "Panduan lengkap layanan imigrasi Indonesia - Paspor, Visa, dokumen perjalanan",
        "services": ["Paspor Biasa", "Paspor Elektronik", "Visa", "SPLP", "Izin Tinggal"]
    },
    "ketenagakerjaan": {
        "name": "Layanan Ketenagakerjaan",
        "description": "Panduan lengkap layanan ketenagakerjaan Indonesia - Kartu Kuning, BPJS Ketenagakerjaan",
        "services": ["Kartu Kuning (AK1)", "BPJS Ketenagakerjaan", "Izin Kerja", "Sertifikasi Kompetensi"]
    },
    "perizinan": {
        "name": "Layanan Perizinan Usaha",
        "description": "Panduan lengkap layanan perizinan usaha Indonesia - SIUP, NIB, IMB, OSS",
        "services": ["NIB", "SIUP", "IMB/PBG", "Izin Lingkungan", "Izin UMKM", "OSS"]
    },
    "sosial": {
        "name": "Layanan Bantuan Sosial",
        "description": "Panduan lengkap layanan bantuan sosial Indonesia - PKH, Bansos, Kartu Sembako",
        "services": ["PKH", "Bansos Tunai", "Kartu Sembako", "BLT", "Bantuan UMKM"]
    },
    "pertanahan": {
        "name": "Layanan Pertanahan",
        "description": "Panduan lengkap layanan pertanahan Indonesia - Sertifikat Tanah, AJB, BPN",
        "services": ["Sertifikat Tanah", "Balik Nama Tanah", "AJB", "PPAT", "Pengukuran Tanah"]
    },
    "hukum": {
        "name": "Layanan Hukum",
        "description": "Panduan lengkap layanan hukum Indonesia - SKCK, Notaris, Legalisasi",
        "services": ["SKCK", "Legalisasi Dokumen", "Notaris", "Apostille", "Pengesahan Tanda Tangan"]
    },
    "pernikahan": {
        "name": "Layanan Pernikahan",
        "description": "Panduan lengkap layanan pernikahan Indonesia - Akta Nikah, KUA, pencatatan perkawinan",
        "services": ["Akta Nikah", "Pencatatan Perkawinan", "KUA", "Akta Cerai", "Legalisasi Nikah"]
    }
}

TOOL_DATA = {
    "cek-nik": {"name": "Cek & Validasi NIK Online", "description": "Validasi dan cek informasi dari Nomor Induk Kependudukan (NIK)", "category": "UtilityApplication"},
    "cek-npwp": {"name": "Cek & Validasi NPWP Online", "description": "Validasi Nomor Pokok Wajib Pajak (NPWP)", "category": "UtilityApplication"},
    "cek-bpjs": {"name": "Cek Status BPJS Kesehatan", "description": "Cek kepesertaan dan iuran BPJS Kesehatan", "category": "UtilityApplication"},
    "cek-nisn": {"name": "Cek NISN Online", "description": "Cek Nomor Induk Siswa Nasional", "category": "UtilityApplication"},
    "cek-npsn": {"name": "Cek NPSN Sekolah Online", "description": "Cek Nomor Pokok Sekolah Nasional", "category": "UtilityApplication"},
    "cek-plat-nomor": {"name": "Cek Plat Nomor Kendaraan", "description": "Cek asal daerah dari plat nomor kendaraan", "category": "UtilityApplication"},
    "cek-masa-berlaku-stnk": {"name": "Cek Masa Berlaku STNK", "description": "Cek jatuh tempo perpanjangan STNK", "category": "UtilityApplication"},
    "kalkulator-pph": {"name": "Kalkulator PPh 21 Online", "description": "Hitung Pajak Penghasilan Pasal 21", "category": "FinanceApplication"},
    "kalkulator-pph-final": {"name": "Kalkulator PPh Final UMKM", "description": "Hitung PPh Final 0.5% untuk UMKM", "category": "FinanceApplication"},
    "kalkulator-pbb": {"name": "Kalkulator PBB Online", "description": "Hitung Pajak Bumi dan Bangunan", "category": "FinanceApplication"},
    "kalkulator-ppn": {"name": "Kalkulator PPN Online", "description": "Hitung Pajak Pertambahan Nilai", "category": "FinanceApplication"},
    "kalkulator-bphtb": {"name": "Kalkulator BPHTB Online", "description": "Hitung Bea Perolehan Hak atas Tanah dan Bangunan", "category": "FinanceApplication"},
    "kalkulator-pajak-motor": {"name": "Kalkulator Pajak Motor Online", "description": "Hitung PKB tahunan sepeda motor", "category": "FinanceApplication"},
    "kalkulator-pajak-mobil": {"name": "Kalkulator Pajak Mobil Online", "description": "Hitung PKB tahunan mobil", "category": "FinanceApplication"},
    "kalkulator-denda-pajak": {"name": "Kalkulator Denda Pajak Kendaraan", "description": "Hitung denda keterlambatan pajak kendaraan", "category": "FinanceApplication"},
    "estimasi-biaya-sim": {"name": "Estimasi Biaya SIM", "description": "Estimasi biaya pembuatan dan perpanjangan SIM", "category": "FinanceApplication"},
    "estimasi-biaya-paspor": {"name": "Estimasi Biaya Paspor", "description": "Estimasi biaya pembuatan paspor", "category": "FinanceApplication"},
    "estimasi-biaya-akta": {"name": "Estimasi Biaya Akta", "description": "Estimasi biaya pengurusan akta", "category": "FinanceApplication"},
    "estimasi-biaya-notaris": {"name": "Estimasi Biaya Notaris", "description": "Estimasi biaya jasa notaris", "category": "FinanceApplication"},
    "estimasi-balik-nama": {"name": "Estimasi Biaya Balik Nama Kendaraan", "description": "Estimasi biaya balik nama motor dan mobil", "category": "FinanceApplication"},
}

PROVINSI_NAMES = {
    "aceh": "Aceh", "sumatera-utara": "Sumatera Utara", "sumatera-barat": "Sumatera Barat",
    "riau": "Riau", "jambi": "Jambi", "sumatera-selatan": "Sumatera Selatan",
    "bengkulu": "Bengkulu", "lampung": "Lampung", "bangka-belitung": "Bangka Belitung",
    "kepulauan-riau": "Kepulauan Riau", "dki-jakarta": "DKI Jakarta", "jawa-barat": "Jawa Barat",
    "jawa-tengah": "Jawa Tengah", "di-yogyakarta": "DI Yogyakarta", "jawa-timur": "Jawa Timur",
    "banten": "Banten", "bali": "Bali", "nusa-tenggara-barat": "Nusa Tenggara Barat",
    "nusa-tenggara-timur": "Nusa Tenggara Timur", "kalimantan-barat": "Kalimantan Barat",
    "kalimantan-tengah": "Kalimantan Tengah", "kalimantan-selatan": "Kalimantan Selatan",
    "kalimantan-timur": "Kalimantan Timur", "kalimantan-utara": "Kalimantan Utara",
    "sulawesi-utara": "Sulawesi Utara", "sulawesi-tengah": "Sulawesi Tengah",
    "sulawesi-selatan": "Sulawesi Selatan", "sulawesi-tenggara": "Sulawesi Tenggara",
    "gorontalo": "Gorontalo", "sulawesi-barat": "Sulawesi Barat", "maluku": "Maluku",
    "maluku-utara": "Maluku Utara", "papua-barat": "Papua Barat", "papua": "Papua",
    "papua-barat-daya": "Papua Barat Daya", "papua-tengah": "Papua Tengah",
    "papua-pegunungan": "Papua Pegunungan", "papua-selatan": "Papua Selatan"
}


def update_html_file(filepath):
    """Update single HTML file with professional JSON-LD"""
    
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Get relative path
    rel_path = str(filepath).replace("/app", "")
    
    # Remove existing JSON-LD scripts
    content = re.sub(r'\s*<script type="application/ld\+json">[\s\S]*?</script>\s*', '\n    ', content)
    
    # Determine page type and generate appropriate JSON-LD
    json_ld = ""
    
    # Homepage
    if rel_path == "/index.html":
        json_ld = generate_homepage_jsonld()
    
    # Tentang page
    elif "/tentang/index.html" in rel_path and "/kontak/" not in rel_path:
        json_ld = generate_tentang_jsonld()
    
    # Provinsi index
    elif rel_path == "/provinsi/index.html":
        items = [{"name": v, "url": f"{BASE_URL}/provinsi/{k}/"} for k, v in PROVINSI_NAMES.items()]
        json_ld = generate_index_page_jsonld(
            "provinsi",
            "Daftar 38 Provinsi Indonesia - Panduan Layanan Publik Lengkap",
            "Daftar lengkap 38 provinsi di Indonesia dengan panduan layanan publik masing-masing daerah",
            f"{BASE_URL}/provinsi/",
            items
        )
    
    # Specific provinsi
    elif rel_path.startswith("/provinsi/") and rel_path.count("/") >= 3:
        parts = rel_path.strip("/").split("/")
        provinsi_slug = parts[1]
        provinsi_name = PROVINSI_NAMES.get(provinsi_slug, provinsi_slug.replace("-", " ").title())
        json_ld = generate_provinsi_jsonld(provinsi_name, provinsi_slug)
    
    # Kota index
    elif rel_path == "/kota/index.html":
        json_ld = generate_index_page_jsonld(
            "kota",
            "Daftar Kota & Kabupaten Indonesia - Panduan Layanan Publik",
            "Daftar lengkap kota dan kabupaten di Indonesia dengan panduan layanan publik",
            f"{BASE_URL}/kota/"
        )
    
    # Specific kota
    elif rel_path.startswith("/kota/") and rel_path.count("/") >= 4:
        parts = rel_path.strip("/").split("/")
        if len(parts) >= 3:
            provinsi_slug = parts[1]
            kota_slug = parts[2]
            provinsi_name = PROVINSI_NAMES.get(provinsi_slug, provinsi_slug.replace("-", " "))
            kota_name = kota_slug.replace("-", " ").title()
            json_ld = generate_kota_jsonld(kota_name, provinsi_name, kota_slug, provinsi_slug)
    
    # Layanan index
    elif rel_path == "/layanan/index.html":
        items = [{"name": v["name"], "url": f"{BASE_URL}/layanan/{k}/"} for k, v in LAYANAN_DATA.items()]
        json_ld = generate_index_page_jsonld(
            "layanan",
            "Panduan Layanan Publik Indonesia - KTP, BPJS, SAMSAT & Lainnya",
            "Panduan lengkap berbagai layanan publik Indonesia - persyaratan, prosedur, biaya, dan lokasi pelayanan",
            f"{BASE_URL}/layanan/",
            items
        )
    
    # Specific layanan
    elif rel_path.startswith("/layanan/") and rel_path.count("/") >= 3:
        parts = rel_path.strip("/").split("/")
        layanan_slug = parts[1]
        if layanan_slug in LAYANAN_DATA:
            data = LAYANAN_DATA[layanan_slug]
            json_ld = generate_layanan_jsonld(data["name"], layanan_slug, data["description"], data["services"])
    
    # Cek-hitung index
    elif rel_path == "/cek-hitung/index.html":
        items = [{"name": v["name"], "url": f"{BASE_URL}/cek-hitung/{k}/"} for k, v in TOOL_DATA.items()]
        json_ld = generate_index_page_jsonld(
            "cek-hitung",
            "Tools Online Gratis - Kalkulator Pajak, Cek NIK & Estimasi Biaya",
            "Kumpulan tools dan kalkulator online gratis untuk layanan publik Indonesia",
            f"{BASE_URL}/cek-hitung/",
            items
        )
    
    # Specific tool
    elif rel_path.startswith("/cek-hitung/") and rel_path.count("/") >= 3:
        parts = rel_path.strip("/").split("/")
        tool_slug = parts[1]
        if tool_slug in TOOL_DATA:
            data = TOOL_DATA[tool_slug]
            json_ld = generate_tool_jsonld(data["name"], tool_slug, data["description"], data["category"])
    
    # Format dokumen
    elif rel_path == "/format-dokumen/index.html":
        json_ld = generate_index_page_jsonld(
            "format-dokumen",
            "Download Template Surat & Format Dokumen Resmi - Gratis",
            "Download gratis template surat dan format dokumen administrasi resmi Indonesia",
            f"{BASE_URL}/format-dokumen/"
        )
    
    # Kontak
    elif "/tentang/kontak/" in rel_path:
        json_ld = f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}},
            {{"@type": "ListItem", "position": 2, "name": "Tentang", "item": "{BASE_URL}/tentang/"}},
            {{"@type": "ListItem", "position": 3, "name": "Kontak"}}
        ]
    }}
    </script>

    <!-- ContactPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "ContactPage",
        "name": "Hubungi Kami - Kontak Portal Layanan Publik Indonesia",
        "description": "Hubungi tim Portal Layanan Publik Indonesia untuk pertanyaan dan masukan",
        "url": "{BASE_URL}/tentang/kontak/",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "mainEntity": {{
            "@type": "Organization",
            "name": "Portal Layanan Publik Indonesia",
            "email": "info@layananpublik.com"
        }}
    }}
    </script>'''
    
    # Default fallback
    if not json_ld:
        # Extract title for generic page
        title_match = re.search(r'<title>([^<]+)</title>', content)
        title = title_match.group(1) if title_match else "Portal Layanan Publik Indonesia"
        
        desc_match = re.search(r'<meta name="description" content="([^"]+)"', content)
        description = desc_match.group(1) if desc_match else ""
        
        canonical_match = re.search(r'<link rel="canonical" href="([^"]+)"', content)
        canonical_url = canonical_match.group(1) if canonical_match else BASE_URL
        
        json_ld = f'''
    <!-- BreadcrumbList -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {{"@type": "ListItem", "position": 1, "name": "Beranda", "item": "{BASE_URL}/"}}
        ]
    }}
    </script>

    <!-- WebPage -->
    <script type="application/ld+json">
    {{
        "@context": "https://schema.org",
        "@type": "WebPage",
        "name": "{title}",
        "description": "{description}",
        "url": "{canonical_url}",
        "isPartOf": {{"@id": "{BASE_URL}/#website"}},
        "inLanguage": "id-ID",
        "dateModified": "{CURRENT_DATE}"
    }}
    </script>'''
    
    # Find position to insert JSON-LD (after robots meta tag)
    robots_match = re.search(r'(<meta name="googlebot"[^>]*>)', content)
    if robots_match:
        insert_pos = robots_match.end()
        content = content[:insert_pos] + json_ld + content[insert_pos:]
    else:
        # Find after viewport
        viewport_match = re.search(r'(<meta name="viewport"[^>]*>)', content)
        if viewport_match:
            insert_pos = viewport_match.end()
            content = content[:insert_pos] + json_ld + content[insert_pos:]
    
    # Write updated content
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)
    
    return True


def main():
    """Main function"""
    html_files = list(Path("/app").rglob("*.html"))
    
    print(f"🔄 Updating JSON-LD for {len(html_files)} HTML files...")
    print("=" * 60)
    
    updated = 0
    for filepath in html_files:
        try:
            update_html_file(filepath)
            rel_path = str(filepath).replace("/app", "")
            print(f"✅ {rel_path}")
            updated += 1
        except Exception as e:
            print(f"❌ Error updating {filepath}: {e}")
    
    print("=" * 60)
    print(f"✅ Updated {updated}/{len(html_files)} files with professional JSON-LD")


if __name__ == "__main__":
    main()
