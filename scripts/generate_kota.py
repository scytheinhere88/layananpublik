#!/usr/bin/env python3
"""
Script untuk generate halaman kota/kabupaten yang belum ada
"""

import os
from pathlib import Path
from datetime import datetime

BASE_URL = "https://layananpublik.com"
CURRENT_DATE = datetime.now().strftime("%Y-%m-%d")

# Data kota/kabupaten yang perlu dibuat
KOTA_DATA = [
    # SUMATERA BARAT
    {"name": "Padang", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Bukittinggi", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Padang Panjang", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Pariaman", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Payakumbuh", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Sawahlunto", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Solok", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kota"},
    {"name": "Agam", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Dharmasraya", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Kepulauan Mentawai", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Lima Puluh Kota", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Padang Pariaman", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Pasaman", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Pasaman Barat", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Pesisir Selatan", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Sijunjung", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Solok Selatan", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},
    {"name": "Tanah Datar", "province": "sumatera-barat", "province_name": "Sumatera Barat", "type": "kabupaten"},

    # RIAU
    {"name": "Pekanbaru", "province": "riau", "province_name": "Riau", "type": "kota"},
    {"name": "Dumai", "province": "riau", "province_name": "Riau", "type": "kota"},
    {"name": "Bengkalis", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Indragiri Hilir", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Indragiri Hulu", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Kampar", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Kepulauan Meranti", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Kuantan Singingi", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Pelalawan", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Rokan Hilir", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Rokan Hulu", "province": "riau", "province_name": "Riau", "type": "kabupaten"},
    {"name": "Siak", "province": "riau", "province_name": "Riau", "type": "kabupaten"},

    # KEPULAUAN RIAU
    {"name": "Batam", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kota"},
    {"name": "Tanjung Pinang", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kota"},
    {"name": "Bintan", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kabupaten"},
    {"name": "Karimun", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kabupaten"},
    {"name": "Kepulauan Anambas", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kabupaten"},
    {"name": "Lingga", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kabupaten"},
    {"name": "Natuna", "province": "kepulauan-riau", "province_name": "Kepulauan Riau", "type": "kabupaten"},

    # JAMBI
    {"name": "Jambi", "province": "jambi", "province_name": "Jambi", "type": "kota"},
    {"name": "Sungai Penuh", "province": "jambi", "province_name": "Jambi", "type": "kota"},
    {"name": "Batang Hari", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Bungo", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Kerinci", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Merangin", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Muaro Jambi", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Sarolangun", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Tanjung Jabung Barat", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Tanjung Jabung Timur", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},
    {"name": "Tebo", "province": "jambi", "province_name": "Jambi", "type": "kabupaten"},

    # SUMATERA SELATAN
    {"name": "Palembang", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kota"},
    {"name": "Lubuklinggau", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kota"},
    {"name": "Pagar Alam", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kota"},
    {"name": "Prabumulih", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kota"},
    {"name": "Banyuasin", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Empat Lawang", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Lahat", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Muara Enim", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Musi Banyuasin", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Musi Rawas", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Musi Rawas Utara", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Ogan Ilir", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Ogan Komering Ilir", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Ogan Komering Ulu", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Ogan Komering Ulu Selatan", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Ogan Komering Ulu Timur", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},
    {"name": "Penukal Abab Lematang Ilir", "province": "sumatera-selatan", "province_name": "Sumatera Selatan", "type": "kabupaten"},

    # BANGKA BELITUNG
    {"name": "Pangkal Pinang", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kota"},
    {"name": "Bangka", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kabupaten"},
    {"name": "Bangka Barat", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kabupaten"},
    {"name": "Bangka Selatan", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kabupaten"},
    {"name": "Bangka Tengah", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kabupaten"},
    {"name": "Belitung", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kabupaten"},
    {"name": "Belitung Timur", "province": "bangka-belitung", "province_name": "Bangka Belitung", "type": "kabupaten"},

    # BENGKULU
    {"name": "Bengkulu", "province": "bengkulu", "province_name": "Bengkulu", "type": "kota"},
    {"name": "Bengkulu Selatan", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Bengkulu Tengah", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Bengkulu Utara", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Kaur", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Kepahiang", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Lebong", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Mukomuko", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Rejang Lebong", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},
    {"name": "Seluma", "province": "bengkulu", "province_name": "Bengkulu", "type": "kabupaten"},

    # LAMPUNG
    {"name": "Bandar Lampung", "province": "lampung", "province_name": "Lampung", "type": "kota"},
    {"name": "Metro", "province": "lampung", "province_name": "Lampung", "type": "kota"},
    {"name": "Lampung Barat", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Lampung Selatan", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Lampung Tengah", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Lampung Timur", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Lampung Utara", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Mesuji", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Pesawaran", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Pesisir Barat", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Pringsewu", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Tanggamus", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Tulang Bawang", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Tulang Bawang Barat", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},
    {"name": "Way Kanan", "province": "lampung", "province_name": "Lampung", "type": "kabupaten"},

    # DKI JAKARTA
    {"name": "Jakarta Pusat", "province": "dki-jakarta", "province_name": "DKI Jakarta", "type": "kota"},
    {"name": "Jakarta Utara", "province": "dki-jakarta", "province_name": "DKI Jakarta", "type": "kota"},
    {"name": "Jakarta Barat", "province": "dki-jakarta", "province_name": "DKI Jakarta", "type": "kota"},
    {"name": "Jakarta Selatan", "province": "dki-jakarta", "province_name": "DKI Jakarta", "type": "kota"},
    {"name": "Jakarta Timur", "province": "dki-jakarta", "province_name": "DKI Jakarta", "type": "kota"},
    {"name": "Kepulauan Seribu", "province": "dki-jakarta", "province_name": "DKI Jakarta", "type": "kabupaten"},

    # BANTEN
    {"name": "Tangerang", "province": "banten", "province_name": "Banten", "type": "kota"},
    {"name": "Tangerang Selatan", "province": "banten", "province_name": "Banten", "type": "kota"},
    {"name": "Serang", "province": "banten", "province_name": "Banten", "type": "kota"},
    {"name": "Cilegon", "province": "banten", "province_name": "Banten", "type": "kota"},
    {"name": "Lebak", "province": "banten", "province_name": "Banten", "type": "kabupaten"},
    {"name": "Pandeglang", "province": "banten", "province_name": "Banten", "type": "kabupaten"},

    # JAWA BARAT
    {"name": "Bandung", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Bekasi", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Bogor", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Cimahi", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Cirebon", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Depok", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Sukabumi", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Tasikmalaya", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Banjar", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kota"},
    {"name": "Bandung Barat", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Ciamis", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Cianjur", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Garut", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Indramayu", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Karawang", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Kuningan", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Majalengka", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Pangandaran", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Purwakarta", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Subang", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},
    {"name": "Sumedang", "province": "jawa-barat", "province_name": "Jawa Barat", "type": "kabupaten"},

    # JAWA TENGAH
    {"name": "Semarang", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kota"},
    {"name": "Magelang", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kota"},
    {"name": "Pekalongan", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kota"},
    {"name": "Salatiga", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kota"},
    {"name": "Surakarta", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kota"},
    {"name": "Tegal", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kota"},
    {"name": "Banjarnegara", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Banyumas", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Batang", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Blora", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Boyolali", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Brebes", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Cilacap", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Demak", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Grobogan", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Jepara", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Karanganyar", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Kebumen", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Kendal", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Klaten", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Kudus", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Pati", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Pemalang", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Purbalingga", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Purworejo", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Rembang", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Sragen", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Sukoharjo", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Temanggung", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Wonogiri", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},
    {"name": "Wonosobo", "province": "jawa-tengah", "province_name": "Jawa Tengah", "type": "kabupaten"},

    # DI YOGYAKARTA
    {"name": "Yogyakarta", "province": "di-yogyakarta", "province_name": "DI Yogyakarta", "type": "kota"},
    {"name": "Bantul", "province": "di-yogyakarta", "province_name": "DI Yogyakarta", "type": "kabupaten"},
    {"name": "Gunung Kidul", "province": "di-yogyakarta", "province_name": "DI Yogyakarta", "type": "kabupaten"},
    {"name": "Kulon Progo", "province": "di-yogyakarta", "province_name": "DI Yogyakarta", "type": "kabupaten"},
    {"name": "Sleman", "province": "di-yogyakarta", "province_name": "DI Yogyakarta", "type": "kabupaten"},

    # JAWA TIMUR
    {"name": "Surabaya", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Malang", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Batu", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Blitar", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Kediri", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Madiun", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Mojokerto", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Pasuruan", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Probolinggo", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kota"},
    {"name": "Bangkalan", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Banyuwangi", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Bojonegoro", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Bondowoso", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Gresik", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Jember", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Jombang", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Lamongan", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Lumajang", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Magetan", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Nganjuk", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Ngawi", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Pacitan", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Pamekasan", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Ponorogo", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Sampang", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Sidoarjo", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Situbondo", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Sumenep", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Trenggalek", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Tuban", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},
    {"name": "Tulungagung", "province": "jawa-timur", "province_name": "Jawa Timur", "type": "kabupaten"},

    # BALI
    {"name": "Denpasar", "province": "bali", "province_name": "Bali", "type": "kota"},
    {"name": "Badung", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Bangli", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Buleleng", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Gianyar", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Jembrana", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Karangasem", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Klungkung", "province": "bali", "province_name": "Bali", "type": "kabupaten"},
    {"name": "Tabanan", "province": "bali", "province_name": "Bali", "type": "kabupaten"},

    # NTB
    {"name": "Mataram", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kota"},
    {"name": "Bima", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kota"},
    {"name": "Dompu", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},
    {"name": "Lombok Barat", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},
    {"name": "Lombok Tengah", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},
    {"name": "Lombok Timur", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},
    {"name": "Lombok Utara", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},
    {"name": "Sumbawa", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},
    {"name": "Sumbawa Barat", "province": "nusa-tenggara-barat", "province_name": "Nusa Tenggara Barat", "type": "kabupaten"},

    # NTT
    {"name": "Kupang", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kota"},
    {"name": "Alor", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Belu", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Ende", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Flores Timur", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Lembata", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Manggarai", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Manggarai Barat", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Manggarai Timur", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Nagekeo", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Ngada", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Rote Ndao", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Sabu Raijua", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Sikka", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Sumba Barat", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Sumba Barat Daya", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Sumba Tengah", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Sumba Timur", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Timor Tengah Selatan", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},
    {"name": "Timor Tengah Utara", "province": "nusa-tenggara-timur", "province_name": "Nusa Tenggara Timur", "type": "kabupaten"},

    # KALIMANTAN BARAT
    {"name": "Pontianak", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kota"},
    {"name": "Singkawang", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kota"},
    {"name": "Bengkayang", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Kapuas Hulu", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Kayong Utara", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Ketapang", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Kubu Raya", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Landak", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Melawi", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Mempawah", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Sambas", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Sanggau", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Sekadau", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},
    {"name": "Sintang", "province": "kalimantan-barat", "province_name": "Kalimantan Barat", "type": "kabupaten"},

    # KALIMANTAN TENGAH
    {"name": "Palangkaraya", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kota"},
    {"name": "Barito Selatan", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Barito Timur", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Barito Utara", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Gunung Mas", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Kapuas", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Katingan", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Kotawaringin Barat", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Kotawaringin Timur", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Lamandau", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Murung Raya", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Pulang Pisau", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Seruyan", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},
    {"name": "Sukamara", "province": "kalimantan-tengah", "province_name": "Kalimantan Tengah", "type": "kabupaten"},

    # KALIMANTAN SELATAN
    {"name": "Banjarmasin", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kota"},
    {"name": "Banjarbaru", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kota"},
    {"name": "Balangan", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Banjar", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Barito Kuala", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Hulu Sungai Selatan", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Hulu Sungai Tengah", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Hulu Sungai Utara", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Kotabaru", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Tabalong", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Tanah Bumbu", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Tanah Laut", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},
    {"name": "Tapin", "province": "kalimantan-selatan", "province_name": "Kalimantan Selatan", "type": "kabupaten"},

    # KALIMANTAN TIMUR
    {"name": "Balikpapan", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kota"},
    {"name": "Bontang", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kota"},
    {"name": "Samarinda", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kota"},
    {"name": "Berau", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},
    {"name": "Kutai Barat", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},
    {"name": "Kutai Kartanegara", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},
    {"name": "Kutai Timur", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},
    {"name": "Mahakam Ulu", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},
    {"name": "Paser", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},
    {"name": "Penajam Paser Utara", "province": "kalimantan-timur", "province_name": "Kalimantan Timur", "type": "kabupaten"},

    # KALIMANTAN UTARA
    {"name": "Tarakan", "province": "kalimantan-utara", "province_name": "Kalimantan Utara", "type": "kota"},
    {"name": "Bulungan", "province": "kalimantan-utara", "province_name": "Kalimantan Utara", "type": "kabupaten"},
    {"name": "Malinau", "province": "kalimantan-utara", "province_name": "Kalimantan Utara", "type": "kabupaten"},
    {"name": "Nunukan", "province": "kalimantan-utara", "province_name": "Kalimantan Utara", "type": "kabupaten"},
    {"name": "Tana Tidung", "province": "kalimantan-utara", "province_name": "Kalimantan Utara", "type": "kabupaten"},

    # SULAWESI UTARA
    {"name": "Manado", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kota"},
    {"name": "Bitung", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kota"},
    {"name": "Kotamobagu", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kota"},
    {"name": "Tomohon", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kota"},
    {"name": "Bolaang Mongondow", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Bolaang Mongondow Selatan", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Bolaang Mongondow Timur", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Bolaang Mongondow Utara", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Kepulauan Sangihe", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Kepulauan Siau Tagulandang Biaro", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Kepulauan Talaud", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Minahasa", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Minahasa Selatan", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Minahasa Tenggara", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},
    {"name": "Minahasa Utara", "province": "sulawesi-utara", "province_name": "Sulawesi Utara", "type": "kabupaten"},

    # SULAWESI TENGAH
    {"name": "Palu", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kota"},
    {"name": "Banggai", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Banggai Kepulauan", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Banggai Laut", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Buol", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Donggala", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Morowali", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Morowali Utara", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Parigi Moutong", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Poso", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Sigi", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Tojo Una-Una", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},
    {"name": "Toli-Toli", "province": "sulawesi-tengah", "province_name": "Sulawesi Tengah", "type": "kabupaten"},

    # SULAWESI SELATAN
    {"name": "Makassar", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kota"},
    {"name": "Palopo", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kota"},
    {"name": "Parepare", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kota"},
    {"name": "Bantaeng", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Barru", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Bone", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Bulukumba", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Enrekang", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Gowa", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Jeneponto", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Kepulauan Selayar", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Luwu", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Luwu Timur", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Luwu Utara", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Maros", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Pangkajene dan Kepulauan", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Pinrang", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Sidenreng Rappang", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Sinjai", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Soppeng", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Takalar", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Tana Toraja", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Toraja Utara", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},
    {"name": "Wajo", "province": "sulawesi-selatan", "province_name": "Sulawesi Selatan", "type": "kabupaten"},

    # SULAWESI TENGGARA
    {"name": "Kendari", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kota"},
    {"name": "Baubau", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kota"},
    {"name": "Bombana", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Buton", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Buton Selatan", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Buton Tengah", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Buton Utara", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Kolaka", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Kolaka Timur", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Kolaka Utara", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Konawe", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Konawe Kepulauan", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Konawe Selatan", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Konawe Utara", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Muna", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Muna Barat", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},
    {"name": "Wakatobi", "province": "sulawesi-tenggara", "province_name": "Sulawesi Tenggara", "type": "kabupaten"},

    # GORONTALO
    {"name": "Gorontalo", "province": "gorontalo", "province_name": "Gorontalo", "type": "kota"},
    {"name": "Boalemo", "province": "gorontalo", "province_name": "Gorontalo", "type": "kabupaten"},
    {"name": "Bone Bolango", "province": "gorontalo", "province_name": "Gorontalo", "type": "kabupaten"},
    {"name": "Gorontalo Utara", "province": "gorontalo", "province_name": "Gorontalo", "type": "kabupaten"},
    {"name": "Pohuwato", "province": "gorontalo", "province_name": "Gorontalo", "type": "kabupaten"},

    # SULAWESI BARAT
    {"name": "Mamuju", "province": "sulawesi-barat", "province_name": "Sulawesi Barat", "type": "kota"},
    {"name": "Majene", "province": "sulawesi-barat", "province_name": "Sulawesi Barat", "type": "kabupaten"},
    {"name": "Mamasa", "province": "sulawesi-barat", "province_name": "Sulawesi Barat", "type": "kabupaten"},
    {"name": "Mamuju Tengah", "province": "sulawesi-barat", "province_name": "Sulawesi Barat", "type": "kabupaten"},
    {"name": "Mamuju Utara", "province": "sulawesi-barat", "province_name": "Sulawesi Barat", "type": "kabupaten"},
    {"name": "Polewali Mandar", "province": "sulawesi-barat", "province_name": "Sulawesi Barat", "type": "kabupaten"},

    # MALUKU
    {"name": "Ambon", "province": "maluku", "province_name": "Maluku", "type": "kota"},
    {"name": "Tual", "province": "maluku", "province_name": "Maluku", "type": "kota"},
    {"name": "Buru", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Buru Selatan", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Kepulauan Aru", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Maluku Barat Daya", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Maluku Tengah", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Maluku Tenggara", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Maluku Tenggara Barat", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Seram Bagian Barat", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},
    {"name": "Seram Bagian Timur", "province": "maluku", "province_name": "Maluku", "type": "kabupaten"},

    # MALUKU UTARA
    {"name": "Ternate", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kota"},
    {"name": "Tidore Kepulauan", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kota"},
    {"name": "Halmahera Barat", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Halmahera Selatan", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Halmahera Tengah", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Halmahera Timur", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Halmahera Utara", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Kepulauan Sula", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Pulau Morotai", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},
    {"name": "Pulau Taliabu", "province": "maluku-utara", "province_name": "Maluku Utara", "type": "kabupaten"},

    # PAPUA
    {"name": "Jayapura", "province": "papua", "province_name": "Papua", "type": "kota"},
    {"name": "Biak Numfor", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Keerom", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Kepulauan Yapen", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Mamberamo Raya", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Mamberamo Tengah", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Sarmi", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Supiori", "province": "papua", "province_name": "Papua", "type": "kabupaten"},
    {"name": "Waropen", "province": "papua", "province_name": "Papua", "type": "kabupaten"},

    # PAPUA BARAT
    {"name": "Sorong", "province": "papua-barat", "province_name": "Papua Barat", "type": "kota"},
    {"name": "Fak-Fak", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Kaimana", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Manokwari", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Manokwari Selatan", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Maybrat", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Pegunungan Arfak", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Raja Ampat", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Sorong Selatan", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Tambrauw", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Teluk Bintuni", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
    {"name": "Teluk Wondama", "province": "papua-barat", "province_name": "Papua Barat", "type": "kabupaten"},
]


def name_to_slug(name):
    """Convert name to URL slug"""
    return name.lower().replace(" ", "-").replace("'", "")


def generate_kota_html(kota):
    """Generate HTML content for a kota/kabupaten page"""
    name = kota["name"]
    province = kota["province"]
    province_name = kota["province_name"]
    kota_type = kota["type"]
    slug = name_to_slug(name)
    
    canonical_url = f"{BASE_URL}/kota/{province}/{slug}/"
    title = f"Layanan Publik {name} - Panduan Lengkap & Alamat Kantor"
    description = f"Panduan lengkap layanan publik di {name}, {province_name} - KTP, KK, BPJS, SAMSAT, dan layanan pemerintah lainnya"
    type_label = "Kota" if kota_type == "kota" else "Kabupaten"
    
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
            {{"@type": "ListItem", "position": 3, "name": "{province_name}", "item": "{BASE_URL}/kota/{province}/"}},
            {{"@type": "ListItem", "position": 4, "name": "{name}"}}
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
        "about": {{"@type": "City", "name": "{name}"}},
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
        "name": "{name}",
        "url": "{canonical_url}",
        "containedInPlace": {{
            "@type": "AdministrativeArea",
            "name": "Provinsi {province_name}"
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
        "name": "Pemerintah {type_label} {name}",
        "areaServed": {{
            "@type": "City",
            "name": "{name}"
        }},
        "containedInPlace": {{"@type": "AdministrativeArea", "name": "Provinsi {province_name}"}},
        "serviceType": ["Layanan Kependudukan", "Layanan Kesehatan", "Layanan Pajak", "SAMSAT", "Perizinan"]
    }}
    </script>
    <title>{title}</title>
    <meta name="description" content="{description}">
    <meta name="keywords" content="{slug}, layanan publik {slug}, ktp {slug}, samsat {province}">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        :root {{
            --primary-blue: #0B3C5D;
            --secondary-blue: #164863;
            --white: #FFFFFF;
            --light-gray: #F2F4F6;
            --soft-gold: #C9A24D;
            --text-primary: #1A1A1A;
            --text-secondary: #4A4A4A;
            --border-color: #D1D5DB;
            --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.1);
            --shadow-md: 0 4px 6px rgba(0, 0, 0, 0.1);
        }}

        body {{
            font-family: 'Inter', sans-serif;
            font-size: 16px;
            line-height: 1.6;
            color: var(--text-primary);
            background: var(--white);
        }}

        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 0 20px;
        }}

        .top-bar {{
            background: var(--primary-blue);
            color: var(--white);
            padding: 8px 0;
            font-size: 13px;
        }}

        .top-bar .container {{
            display: flex;
            justify-content: space-between;
            align-items: center;
        }}

        .site-header {{
            background: var(--white);
            border-bottom: 3px solid var(--primary-blue);
            position: sticky;
            top: 0;
            z-index: 1000;
            box-shadow: var(--shadow-sm);
        }}

        .header-inner {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 15px 0;
        }}

        .logo {{
            display: flex;
            align-items: center;
            gap: 12px;
            text-decoration: none;
        }}

        .logo-icon {{
            width: 50px;
            height: 50px;
            background: linear-gradient(135deg, var(--primary-blue), var(--secondary-blue));
            border-radius: 8px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            color: var(--white);
            font-weight: 700;
        }}

        .site-name {{
            font-size: 22px;
            font-weight: 700;
            color: var(--primary-blue);
        }}

        .site-tagline {{
            font-size: 11px;
            color: var(--text-secondary);
            font-weight: 500;
            text-transform: uppercase;
            letter-spacing: 0.5px;
        }}

        .main-navigation ul {{
            display: flex;
            list-style: none;
            gap: 5px;
        }}

        .main-navigation a {{
            color: var(--text-primary);
            text-decoration: none;
            padding: 12px 20px;
            border-radius: 6px;
            font-weight: 500;
            font-size: 15px;
            transition: all 0.2s;
        }}

        .main-navigation a:hover {{
            background: var(--light-gray);
            color: var(--primary-blue);
        }}

        .main-navigation .nav-active {{
            background: var(--primary-blue);
            color: var(--white);
        }}

        .breadcrumb {{
            background: var(--light-gray);
            padding: 15px 0;
            border-bottom: 1px solid var(--border-color);
        }}

        .breadcrumb-nav {{
            display: flex;
            align-items: center;
            gap: 10px;
            font-size: 14px;
        }}

        .breadcrumb-nav a {{
            color: var(--primary-blue);
            text-decoration: none;
        }}

        .city-hero {{
            background: linear-gradient(135deg, var(--primary-blue), var(--secondary-blue));
            color: var(--white);
            padding: 50px 0;
            text-align: center;
        }}

        .city-hero h1 {{
            font-size: 42px;
            font-weight: 700;
            margin-bottom: 10px;
        }}

        .city-location {{
            font-size: 18px;
            opacity: 0.95;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 8px;
        }}

        .services-section {{
            padding: 80px 0;
            background: var(--white);
        }}

        .section-title {{
            font-size: 32px;
            font-weight: 700;
            text-align: center;
            margin-bottom: 15px;
            color: var(--primary-blue);
        }}

        .section-subtitle {{
            text-align: center;
            color: var(--text-secondary);
            margin-bottom: 50px;
        }}

        .services-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 25px;
        }}

        .service-card {{
            background: var(--light-gray);
            border: 2px solid var(--border-color);
            border-radius: 12px;
            padding: 30px 20px;
            text-align: center;
            transition: all 0.3s;
            cursor: pointer;
        }}

        .service-card:hover {{
            border-color: var(--primary-blue);
            background: var(--white);
            box-shadow: var(--shadow-md);
            transform: translateY(-3px);
        }}

        .service-icon {{
            font-size: 48px;
            margin-bottom: 15px;
        }}

        .service-card h3 {{
            font-size: 18px;
            color: var(--primary-blue);
            margin-bottom: 8px;
            font-weight: 700;
        }}

        .service-card p {{
            color: var(--text-secondary);
            font-size: 14px;
        }}

        .tools-section {{
            padding: 80px 0;
            background: var(--light-gray);
        }}

        .tools-grid {{
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 30px;
        }}

        .tool-card {{
            background: var(--white);
            border: 2px solid var(--border-color);
            border-radius: 12px;
            padding: 30px;
            transition: all 0.3s;
        }}

        .tool-card:hover {{
            border-color: var(--primary-blue);
            box-shadow: var(--shadow-md);
        }}

        .tool-icon {{
            width: 60px;
            height: 60px;
            background: linear-gradient(135deg, var(--primary-blue), var(--secondary-blue));
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 28px;
            color: var(--white);
            margin-bottom: 20px;
        }}

        .tool-card h3 {{
            font-size: 20px;
            color: var(--primary-blue);
            margin-bottom: 10px;
            font-weight: 700;
        }}

        .tool-card p {{
            color: var(--text-secondary);
            font-size: 15px;
            margin-bottom: 20px;
        }}

        .tool-btn {{
            display: inline-block;
            background: var(--primary-blue);
            color: var(--white);
            padding: 10px 24px;
            border-radius: 6px;
            text-decoration: none;
            font-weight: 600;
            font-size: 14px;
            transition: all 0.2s;
        }}

        .tool-btn:hover {{
            background: var(--secondary-blue);
        }}

        .contact-section {{
            padding: 80px 0;
            background: var(--white);
        }}

        .contact-box {{
            background: var(--light-gray);
            border-left: 5px solid var(--primary-blue);
            border-radius: 12px;
            padding: 40px;
            max-width: 800px;
            margin: 0 auto;
        }}

        .contact-box h3 {{
            font-size: 24px;
            color: var(--primary-blue);
            margin-bottom: 20px;
            font-weight: 700;
        }}

        .contact-grid {{
            display: grid;
            grid-template-columns: repeat(2, 1fr);
            gap: 20px;
        }}

        .contact-item {{
            display: flex;
            align-items: center;
            gap: 15px;
        }}

        .contact-icon {{
            width: 50px;
            height: 50px;
            background: var(--primary-blue);
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            color: var(--white);
        }}

        .contact-info h4 {{
            font-size: 16px;
            color: var(--primary-blue);
            margin-bottom: 5px;
            font-weight: 600;
        }}

        .contact-info p {{
            font-size: 14px;
            color: var(--text-secondary);
        }}

        .site-footer {{
            background: var(--primary-blue);
            color: var(--white);
            padding: 60px 0 30px;
        }}

        .footer-grid {{
            display: grid;
            grid-template-columns: repeat(4, 1fr);
            gap: 50px;
            margin-bottom: 50px;
        }}

        .footer-column h3 {{
            color: var(--white);
            font-size: 18px;
            margin-bottom: 20px;
            font-weight: 600;
        }}

        .footer-column ul {{
            list-style: none;
        }}

        .footer-column li {{
            margin-bottom: 12px;
        }}

        .footer-column a {{
            color: rgba(255, 255, 255, 0.85);
            text-decoration: none;
            font-size: 14px;
            transition: all 0.2s;
        }}

        .footer-column a:hover {{
            color: var(--white);
        }}

        .footer-bottom {{
            border-top: 1px solid rgba(255, 255, 255, 0.2);
            padding-top: 30px;
            text-align: center;
            font-size: 14px;
            opacity: 0.9;
        }}

        @media (max-width: 768px) {{
            .city-hero h1 {{
                font-size: 28px;
            }}

            .services-grid {{
                grid-template-columns: repeat(2, 1fr);
            }}

            .tools-grid,
            .contact-grid,
            .footer-grid {{
                grid-template-columns: 1fr;
            }}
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
            <a href="/provinsi/">Provinsi</a>
            <span>›</span>
            <a href="/provinsi/{province}/">{province_name}</a>
            <span>›</span>
            <span>{name}</span>
        </nav>
    </div>
</div>

<section class="city-hero">
    <div class="container">
        <h1>🏙️ {name}</h1>
        <div class="city-location">
            <span>📍 Provinsi {province_name}</span>
        </div>
    </div>
</section>

<section class="services-section">
    <div class="container">
        <h2 class="section-title">Layanan Publik Utama</h2>
        <p class="section-subtitle">Panduan lengkap layanan pemerintah yang tersedia di {name}</p>

        <div class="services-grid">
            <div class="service-card" onclick="location.href='/layanan/identitas/'">
                <div class="service-icon">🪪</div>
                <h3>Kependudukan</h3>
                <p>KTP, KK, Akta Kelahiran</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/kesehatan/'">
                <div class="service-icon">🏥</div>
                <h3>Kesehatan</h3>
                <p>BPJS, Puskesmas, RS</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/pajak/'">
                <div class="service-icon">💰</div>
                <h3>Pajak</h3>
                <p>NPWP, PBB, Pajak Daerah</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/kendaraan/'">
                <div class="service-icon">🚗</div>
                <h3>Kendaraan</h3>
                <p>SIM, STNK, SAMSAT</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/pendidikan/'">
                <div class="service-icon">🎓</div>
                <h3>Pendidikan</h3>
                <p>NISN, Beasiswa</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/sosial/'">
                <div class="service-icon">🤝</div>
                <h3>Sosial</h3>
                <p>Bantuan Sosial, PKH</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/perizinan/'">
                <div class="service-icon">📜</div>
                <h3>Perizinan</h3>
                <p>IMB, SIUP, Izin Usaha</p>
            </div>

            <div class="service-card" onclick="location.href='/layanan/ketenagakerjaan/'">
                <div class="service-icon">💼</div>
                <h3>Ketenagakerjaan</h3>
                <p>Kartu Kuning, BPJS TK</p>
            </div>
        </div>
    </div>
</section>

<section class="tools-section">
    <div class="container">
        <h2 class="section-title">Tools & Kalkulator</h2>
        <p class="section-subtitle">Hitung dan cek keperluan administrasi Anda</p>

        <div class="tools-grid">
            <div class="tool-card">
                <div class="tool-icon">🧮</div>
                <h3>Kalkulator Pajak</h3>
                <p>Hitung PPh 21, PBB, dan pajak kendaraan</p>
                <a href="/cek-hitung/" class="tool-btn">Hitung Sekarang</a>
            </div>

            <div class="tool-card">
                <div class="tool-icon">✅</div>
                <h3>Cek NIK & NPWP</h3>
                <p>Validasi NIK, NPWP, dan data kependudukan</p>
                <a href="/cek-hitung/cek-nik/" class="tool-btn">Cek Sekarang</a>
            </div>

            <div class="tool-card">
                <div class="tool-icon">📄</div>
                <h3>Template Dokumen</h3>
                <p>Download format surat keterangan, formulir</p>
                <a href="/format-dokumen/" class="tool-btn">Download Template</a>
            </div>
        </div>
    </div>
</section>

<section class="contact-section">
    <div class="container">
        <h2 class="section-title">Kontak Darurat & Penting</h2>
        <p class="section-subtitle">Nomor telepon layanan darurat dan informasi penting</p>

        <div class="contact-box">
            <h3>Nomor Penting</h3>
            <div class="contact-grid">
                <div class="contact-item">
                    <div class="contact-icon">🚨</div>
                    <div class="contact-info">
                        <h4>Polisi</h4>
                        <p>110</p>
                    </div>
                </div>

                <div class="contact-item">
                    <div class="contact-icon">🚑</div>
                    <div class="contact-info">
                        <h4>Ambulans</h4>
                        <p>118 / 119</p>
                    </div>
                </div>

                <div class="contact-item">
                    <div class="contact-icon">🚒</div>
                    <div class="contact-info">
                        <h4>Pemadam Kebakaran</h4>
                        <p>113</p>
                    </div>
                </div>

                <div class="contact-item">
                    <div class="contact-icon">🏥</div>
                    <div class="contact-info">
                        <h4>BPJS Kesehatan</h4>
                        <p>1500 400</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
</section>

<footer class="site-footer">
    <div class="container">
        <div class="footer-grid">
            <div class="footer-column">
                <h3>Navigasi</h3>
                <ul>
                    <li><a href="/">Beranda</a></li>
                    <li><a href="/provinsi/">Provinsi</a></li>
                    <li><a href="/kota/">Kota</a></li>
                    <li><a href="/layanan/">Layanan</a></li>
                </ul>
            </div>
            
            <div class="footer-column">
                <h3>Layanan</h3>
                <ul>
                    <li><a href="/layanan/identitas/">Identitas</a></li>
                    <li><a href="/layanan/kesehatan/">Kesehatan</a></li>
                    <li><a href="/layanan/pajak/">Pajak</a></li>
                    <li><a href="/layanan/kendaraan/">Kendaraan</a></li>
                </ul>
            </div>
            
            <div class="footer-column">
                <h3>Tools</h3>
                <ul>
                    <li><a href="/format-dokumen/">Format Dokumen</a></li>
                    <li><a href="/cek-hitung/">Cek & Hitung</a></li>
                    <li><a href="/panduan/">Panduan</a></li>
                </ul>
            </div>
            
            <div class="footer-column">
                <h3>Informasi</h3>
                <ul>
                    <li><a href="/tentang/">Tentang</a></li>
                    <li><a href="/tentang/disclaimer/">Disclaimer</a></li>
                    <li><a href="/tentang/kontak/">Kontak</a></li>
                </ul>
            </div>
        </div>
        
        <div class="footer-bottom">
            <p>&copy; 2024 LayananPublik.com - Portal Informasi Layanan Publik Indonesia</p>
        </div>
    </div>
</footer>

</body>
</html>'''
    
    return html


def main():
    """Main function to generate all kota pages"""
    
    created = 0
    skipped = 0
    
    print(f"🔄 Generating {len(KOTA_DATA)} kota/kabupaten pages...")
    print("=" * 60)
    
    for kota in KOTA_DATA:
        slug = name_to_slug(kota["name"])
        province = kota["province"]
        
        # Create directory path
        dir_path = Path(f"/app/kota/{province}/{slug}")
        file_path = dir_path / "index.html"
        
        # Check if already exists
        if file_path.exists():
            print(f"⏭️  Skip (exists): /kota/{province}/{slug}/")
            skipped += 1
            continue
        
        # Create directory
        dir_path.mkdir(parents=True, exist_ok=True)
        
        # Generate HTML
        html_content = generate_kota_html(kota)
        
        # Write file
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ Created: /kota/{province}/{slug}/")
        created += 1
    
    print("=" * 60)
    print(f"✅ Created: {created} new pages")
    print(f"⏭️  Skipped: {skipped} existing pages")
    print(f"📊 Total: {len(KOTA_DATA)} kota/kabupaten")


if __name__ == "__main__":
    main()
