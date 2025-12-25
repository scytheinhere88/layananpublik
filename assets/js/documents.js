const documentTemplates = {
    'surat-keterangan-domisili': {
        title: 'Surat Keterangan Domisili',
        category: 'surat-keterangan',
        content: `SURAT KETERANGAN DOMISILI
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini Ketua RT [NOMOR_RT] / RW [NOMOR_RW] Kelurahan [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA], dengan ini menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Agama                   : [AGAMA]
Pekerjaan               : [PEKERJAAN]
Status Perkawinan       : [STATUS_KAWIN]

Alamat Lengkap:
[ALAMAT_LENGKAP]

Adalah benar berdomisili di wilayah RT [NOMOR_RT] / RW [NOMOR_RW] Kelurahan [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA].

Surat keterangan ini dibuat untuk keperluan: [KEPERLUAN]

Demikian surat keterangan ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                Ketua RT [NOMOR_RT]


                                                [NAMA_KETUA_RT]`
    },

    'surat-keterangan-tidak-mampu': {
        title: 'Surat Keterangan Tidak Mampu (SKTM)',
        category: 'surat-keterangan',
        content: `SURAT KETERANGAN TIDAK MAMPU
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini Lurah [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA], menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Agama                   : [AGAMA]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]

Nama orang tua/wali yang bersangkutan:
Nama Ayah               : [NAMA_AYAH]
Pekerjaan               : [PEKERJAAN_AYAH]
Nama Ibu                : [NAMA_IBU]
Pekerjaan               : [PEKERJAAN_IBU]

Orang tua/wali tersebut adalah benar-benar termasuk keluarga TIDAK MAMPU di wilayah kami.

Surat keterangan ini dibuat untuk keperluan: [KEPERLUAN]

Demikian surat keterangan ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                Lurah [NAMA_KELURAHAN]


                                                [NAMA_LURAH]
                                                NIP. [NIP_LURAH]`
    },

    'surat-keterangan-usaha': {
        title: 'Surat Keterangan Usaha',
        category: 'surat-keterangan',
        content: `SURAT KETERANGAN USAHA
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini Ketua RT [NOMOR_RT] / RW [NOMOR_RW] Kelurahan [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA], dengan ini menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Agama                   : [AGAMA]
Alamat                  : [ALAMAT_LENGKAP]

Adalah benar memiliki dan menjalankan usaha dengan data sebagai berikut:

Nama Usaha              : [NAMA_USAHA]
Jenis Usaha             : [JENIS_USAHA]
Alamat Usaha            : [ALAMAT_USAHA]
Mulai Usaha             : [TANGGAL_MULAI_USAHA]

Surat keterangan ini dibuat untuk keperluan: [KEPERLUAN]

Demikian surat keterangan ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                Ketua RT [NOMOR_RT]


                                                [NAMA_KETUA_RT]`
    },

    'surat-keterangan-kerja': {
        title: 'Surat Keterangan Kerja',
        category: 'surat-keterangan',
        content: `SURAT KETERANGAN KERJA
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_HRD]
Jabatan                 : [JABATAN_HRD]
Perusahaan              : [NAMA_PERUSAHAAN]

Dengan ini menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Alamat                  : [ALAMAT_LENGKAP]

Adalah benar karyawan/karyawati di [NAMA_PERUSAHAAN] dengan data sebagai berikut:

Jabatan                 : [JABATAN_KARYAWAN]
Divisi/Bagian           : [DIVISI]
Status Karyawan         : [STATUS_KARYAWAN]
Masa Kerja              : Sejak [TANGGAL_MULAI_KERJA]

Surat keterangan ini dibuat untuk keperluan: [KEPERLUAN]

Demikian surat keterangan ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                [NAMA_PERUSAHAAN]
                                                [JABATAN_HRD]


                                                [NAMA_HRD]`
    },

    'surat-keterangan-penghasilan': {
        title: 'Surat Keterangan Penghasilan',
        category: 'surat-keterangan',
        content: `SURAT KETERANGAN PENGHASILAN
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_HRD]
Jabatan                 : [JABATAN_HRD]
Perusahaan              : [NAMA_PERUSAHAAN]

Dengan ini menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Jabatan                 : [JABATAN_KARYAWAN]
Divisi/Bagian           : [DIVISI]

Mempunyai penghasilan sebagai berikut:

Gaji Pokok              : Rp [GAJI_POKOK]
Tunjangan               : Rp [TUNJANGAN]
Total Penghasilan/Bulan : Rp [TOTAL_PENGHASILAN]

Surat keterangan ini dibuat untuk keperluan: [KEPERLUAN]

Demikian surat keterangan ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                [NAMA_PERUSAHAAN]
                                                [JABATAN_HRD]


                                                [NAMA_HRD]`
    },

    'surat-keterangan-sehat': {
        title: 'Surat Keterangan Sehat',
        category: 'surat-keterangan',
        content: `SURAT KETERANGAN SEHAT
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini:

Nama Dokter             : [NAMA_DOKTER]
SIP                     : [NOMOR_SIP]
Tempat Praktek          : [NAMA_KLINIK]

Menerangkan bahwa telah memeriksa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Alamat                  : [ALAMAT_LENGKAP]

Hasil Pemeriksaan:
Tekanan Darah           : [TEKANAN_DARAH] mmHg
Tinggi Badan            : [TINGGI_BADAN] cm
Berat Badan             : [BERAT_BADAN] kg
Golongan Darah          : [GOLONGAN_DARAH]

Kesimpulan: Berdasarkan pemeriksaan yang telah dilakukan, yang bersangkutan dalam keadaan SEHAT dan tidak ada kelainan yang dapat menghambat aktivitas.

Surat keterangan ini dibuat untuk keperluan: [KEPERLUAN]

Demikian surat keterangan ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                Dokter Pemeriksa


                                                [NAMA_DOKTER]
                                                SIP. [NOMOR_SIP]`
    },

    'surat-permohonan-izin': {
        title: 'Surat Permohonan Izin',
        category: 'surat-permohonan',
        content: `SURAT PERMOHONAN IZIN

                                                [KOTA], [TANGGAL]

Kepada Yth.
[NAMA_PEJABAT]
[JABATAN]
[NAMA_INSTANSI]
Di [KOTA]

Dengan hormat,

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMOHON]
Jabatan/Status          : [JABATAN_PEMOHON]
Organisasi/Instansi     : [NAMA_ORGANISASI]
Alamat                  : [ALAMAT_LENGKAP]
No. Telepon             : [NOMOR_TELEPON]

Dengan ini mengajukan permohonan izin untuk menyelenggarakan kegiatan:

Nama Kegiatan           : [NAMA_KEGIATAN]
Jenis Kegiatan          : [JENIS_KEGIATAN]
Waktu Pelaksanaan       : [TANGGAL_KEGIATAN]
Tempat                  : [TEMPAT_KEGIATAN]
Jumlah Peserta          : [JUMLAH_PESERTA] orang
Penanggung Jawab        : [NAMA_PJ]

Sebagai bahan pertimbangan, kami lampirkan:
1. [LAMPIRAN_1]
2. [LAMPIRAN_2]
3. [LAMPIRAN_3]

Demikian surat permohonan ini kami sampaikan. Atas perhatian dan izin yang diberikan, kami ucapkan terima kasih.


                                                Hormat kami,


                                                [NAMA_PEMOHON]
                                                [JABATAN_PEMOHON]`
    },

    'surat-permohonan-pindah': {
        title: 'Surat Permohonan Pindah',
        category: 'surat-permohonan',
        content: `SURAT PERMOHONAN PINDAH

                                                [KOTA], [TANGGAL]

Kepada Yth.
Kepala Dinas Kependudukan dan Catatan Sipil
[NAMA_KOTA]
Di [KOTA]

Dengan hormat,

Yang bertanda tangan di bawah ini:

Nama Kepala Keluarga    : [NAMA_KK]
NIK                     : [NIK_KK]
No. Kartu Keluarga      : [NOMOR_KK]
Alamat Asal             : [ALAMAT_ASAL]

Dengan ini mengajukan permohonan pindah ke:

Alamat Tujuan           : [ALAMAT_TUJUAN]
RT/RW                   : [RT_TUJUAN] / [RW_TUJUAN]
Kelurahan               : [KELURAHAN_TUJUAN]
Kecamatan               : [KECAMATAN_TUJUAN]
Kota/Kabupaten          : [KOTA_TUJUAN]
Provinsi                : [PROVINSI_TUJUAN]

Alasan Pindah           : [ALASAN_PINDAH]

Anggota keluarga yang ikut pindah:
1. [NAMA_ANGGOTA_1] - NIK: [NIK_1]
2. [NAMA_ANGGOTA_2] - NIK: [NIK_2]
3. [NAMA_ANGGOTA_3] - NIK: [NIK_3]

Sebagai bahan pertimbangan, kami lampirkan:
1. Fotocopy Kartu Keluarga
2. Fotocopy KTP seluruh anggota keluarga
3. Surat Pengantar RT/RW

Demikian permohonan ini kami sampaikan. Atas perhatian dan bantuannya, kami ucapkan terima kasih.


                                                Hormat saya,
                                                Pemohon


                                                [NAMA_KK]`
    },

    'surat-permohonan-bantuan': {
        title: 'Surat Permohonan Bantuan',
        category: 'surat-permohonan',
        content: `SURAT PERMOHONAN BANTUAN

                                                [KOTA], [TANGGAL]

Kepada Yth.
[NAMA_PEJABAT]
[JABATAN]
[NAMA_INSTANSI/PERUSAHAAN]
Di [KOTA]

Dengan hormat,

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMOHON]
Jabatan                 : [JABATAN_PEMOHON]
Organisasi              : [NAMA_ORGANISASI]
Alamat                  : [ALAMAT_LENGKAP]
No. Telepon             : [NOMOR_TELEPON]
Email                   : [EMAIL]

Dengan ini mengajukan permohonan bantuan untuk kegiatan:

Nama Kegiatan           : [NAMA_KEGIATAN]
Waktu Pelaksanaan       : [TANGGAL_KEGIATAN]
Tempat                  : [TEMPAT_KEGIATAN]
Tujuan Kegiatan         : [TUJUAN_KEGIATAN]

Bentuk Bantuan yang Diharapkan:
[BENTUK_BANTUAN]

Rencana Anggaran:
Total Kebutuhan Dana    : Rp [TOTAL_ANGGARAN]
Sumber Dana Sendiri     : Rp [DANA_SENDIRI]
Bantuan yang Dimohonkan : Rp [BANTUAN_DIMOHONKAN]

Sebagai bahan pertimbangan, kami lampirkan:
1. Proposal Kegiatan
2. Rencana Anggaran Biaya (RAB)
3. Struktur Organisasi
4. [LAMPIRAN_TAMBAHAN]

Demikian surat permohonan ini kami sampaikan. Atas perhatian dan bantuan yang diberikan, kami ucapkan terima kasih.


                                                Hormat kami,


                                                [NAMA_PEMOHON]
                                                [JABATAN_PEMOHON]`
    },

    'surat-permohonan-cuti': {
        title: 'Surat Permohonan Cuti',
        category: 'surat-permohonan',
        content: `SURAT PERMOHONAN CUTI

                                                [KOTA], [TANGGAL]

Kepada Yth.
[NAMA_ATASAN]
[JABATAN_ATASAN]
[NAMA_PERUSAHAAN]
Di Tempat

Dengan hormat,

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_KARYAWAN]
NIK/ID Karyawan         : [NIK_KARYAWAN]
Jabatan                 : [JABATAN]
Divisi/Bagian           : [DIVISI]

Dengan ini mengajukan permohonan cuti:

Jenis Cuti              : [JENIS_CUTI]
Tanggal Mulai           : [TANGGAL_MULAI]
Tanggal Selesai         : [TANGGAL_SELESAI]
Jumlah Hari             : [JUMLAH_HARI] hari
Alasan                  : [ALASAN_CUTI]

Selama cuti, pekerjaan saya akan dikoordinasikan dengan:
Nama                    : [NAMA_PENGGANTI]
Jabatan                 : [JABATAN_PENGGANTI]

Alamat selama cuti      : [ALAMAT_SELAMA_CUTI]
No. Telepon             : [NOMOR_TELEPON]

Demikian permohonan ini saya sampaikan. Atas perhatian dan persetujuannya, saya ucapkan terima kasih.


                                                Hormat saya,


                                                [NAMA_KARYAWAN]


Menyetujui,
[JABATAN_ATASAN]


[NAMA_ATASAN]`
    },

    'surat-permohonan-magang': {
        title: 'Surat Permohonan Magang',
        category: 'surat-permohonan',
        content: `SURAT PERMOHONAN MAGANG

                                                [KOTA], [TANGGAL]

Kepada Yth.
[NAMA_PEJABAT_HRD]
HRD Manager
[NAMA_PERUSAHAAN]
Di [KOTA]

Dengan hormat,

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_MAHASISWA]
NIM/NIS                 : [NOMOR_NIM]
Program Studi           : [PROGRAM_STUDI]
Semester                : [SEMESTER]
Universitas/Sekolah     : [NAMA_UNIVERSITAS]
Alamat                  : [ALAMAT_LENGKAP]
No. Telepon             : [NOMOR_TELEPON]
Email                   : [EMAIL]

Dengan ini mengajukan permohonan untuk melaksanakan kegiatan magang/praktik kerja di [NAMA_PERUSAHAAN].

Periode Magang yang Diajukan:
Mulai                   : [TANGGAL_MULAI]
Selesai                 : [TANGGAL_SELESAI]
Durasi                  : [DURASI_MINGGU] minggu / [DURASI_BULAN] bulan

Bidang/Divisi yang Diminati:
[BIDANG_DIMINATI]

Tujuan Magang:
[TUJUAN_MAGANG]

Sebagai bahan pertimbangan, saya lampirkan:
1. Curriculum Vitae (CV)
2. Transkrip Nilai
3. Surat Pengantar dari Kampus
4. Fotocopy KTP
5. Pas Foto

Demikian surat permohonan ini saya sampaikan. Besar harapan saya untuk dapat diterima magang di perusahaan Bapak/Ibu. Atas perhatian dan kesempatannya, saya ucapkan terima kasih.


                                                Hormat saya,


                                                [NAMA_MAHASISWA]`
    },

    'surat-permohonan-beasiswa': {
        title: 'Surat Permohonan Beasiswa',
        category: 'surat-permohonan',
        content: `SURAT PERMOHONAN BEASISWA

                                                [KOTA], [TANGGAL]

Kepada Yth.
[NAMA_PEMBERI_BEASISWA]
[NAMA_INSTANSI/LEMBAGA]
Di [KOTA]

Dengan hormat,

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_MAHASISWA]
NIM                     : [NOMOR_NIM]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Program Studi           : [PROGRAM_STUDI]
Semester                : [SEMESTER]
IPK                     : [IPK]
Universitas             : [NAMA_UNIVERSITAS]
Alamat                  : [ALAMAT_LENGKAP]
No. Telepon             : [NOMOR_TELEPON]
Email                   : [EMAIL]

Data Orang Tua:
Nama Ayah               : [NAMA_AYAH]
Pekerjaan               : [PEKERJAAN_AYAH]
Penghasilan/Bulan       : Rp [PENGHASILAN_AYAH]

Nama Ibu                : [NAMA_IBU]
Pekerjaan               : [PEKERJAAN_IBU]
Penghasilan/Bulan       : Rp [PENGHASILAN_IBU]

Dengan ini mengajukan permohonan beasiswa untuk:
[JENIS_BEASISWA]

Alasan Permohonan:
[ALASAN_PERMOHONAN]

Prestasi yang Pernah Diraih:
1. [PRESTASI_1]
2. [PRESTASI_2]
3. [PRESTASI_3]

Sebagai bahan pertimbangan, saya lampirkan:
1. Fotocopy Kartu Mahasiswa
2. Fotocopy KTP dan Kartu Keluarga
3. Transkrip Nilai
4. Surat Keterangan Tidak Mampu (SKTM)
5. Sertifikat Prestasi
6. Surat Rekomendasi

Demikian surat permohonan ini saya sampaikan. Besar harapan saya untuk dapat menerima bantuan beasiswa ini. Atas perhatian dan bantuannya, saya ucapkan terima kasih.


                                                Hormat saya,


                                                [NAMA_MAHASISWA]`
    },

    'formulir-ktp': {
        title: 'Formulir Pendaftaran KTP',
        category: 'formulir',
        content: `FORMULIR PERMOHONAN KARTU TANDA PENDUDUK ELEKTRONIK (KTP-el)

DATA PEMOHON:

1. Nama Lengkap                 : ________________________________________
2. Nomor KK                     : ________________________________________
3. NIK                          : ________________________________________
4. Nama Lengkap (Sesuai KK)     : ________________________________________
5. Jenis Kelamin                : [ ] Laki-laki  [ ] Perempuan
6. Tempat Lahir                 : ________________________________________
7. Tanggal Lahir                : _____ / _____ / _________
8. Golongan Darah               : [ ] A  [ ] B  [ ] AB  [ ] O  [ ] Tidak Tahu
9. Agama                        : ________________________________________
10. Status Perkawinan           : [ ] Belum Kawin  [ ] Kawin  [ ] Cerai Hidup  [ ] Cerai Mati
11. Pendidikan Terakhir         : ________________________________________
12. Pekerjaan                   : ________________________________________
13. Kewarganegaraan             : [ ] WNI  [ ] WNA Dari: __________________

ALAMAT:

14. Alamat Jalan                : ________________________________________
15. RT / RW                     : ______ / ______
16. Kelurahan/Desa              : ________________________________________
17. Kecamatan                   : ________________________________________
18. Kabupaten/Kota              : ________________________________________
19. Provinsi                    : ________________________________________
20. Kode Pos                    : ________________________________________
21. No. Telepon/HP              : ________________________________________
22. Email                       : ________________________________________

NAMA ORANG TUA:

23. Nama Ayah                   : ________________________________________
24. Nama Ibu                    : ________________________________________

DOKUMEN YANG HARUS DILAMPIRKAN:
[ ] Fotocopy Kartu Keluarga
[ ] Fotocopy Akta Kelahiran
[ ] Surat Pengantar RT/RW
[ ] Pas Foto 3x4 (2 lembar) background merah

PERNYATAAN:
Saya menyatakan bahwa data yang saya isikan adalah benar dan dapat dipertanggungjawabkan.


                                    _____________, _____________
                                    Pemohon,


                                    ________________________
                                    Nama Lengkap

UNTUK PETUGAS:
Diterima tanggal: _______________
Nomor Pendaftaran: ______________
Petugas: ________________________`
    },

    'formulir-kartu-keluarga': {
        title: 'Formulir Kartu Keluarga',
        category: 'formulir',
        content: `FORMULIR PERMOHONAN KARTU KELUARGA (KK)

JENIS PERMOHONAN:
[ ] KK Baru
[ ] Perubahan KK
[ ] Penambahan Anggota Keluarga
[ ] Penghapusan Anggota Keluarga

DATA KEPALA KELUARGA:

1. Nomor KK (jika ada)          : ________________________________________
2. Nama Lengkap                 : ________________________________________
3. NIK                          : ________________________________________
4. Jenis Kelamin                : [ ] Laki-laki  [ ] Perempuan
5. Tempat Lahir                 : ________________________________________
6. Tanggal Lahir                : _____ / _____ / _________
7. Agama                        : ________________________________________
8. Pendidikan                   : ________________________________________
9. Pekerjaan                    : ________________________________________
10. Status Perkawinan           : ________________________________________
11. Tanggal Perkawinan          : _____ / _____ / _________
12. Nama Ayah                   : ________________________________________
13. Nama Ibu                    : ________________________________________

ALAMAT KELUARGA:

14. Alamat                      : ________________________________________
                                  ________________________________________
15. RT / RW                     : ______ / ______
16. Kelurahan/Desa              : ________________________________________
17. Kecamatan                   : ________________________________________
18. Kabupaten/Kota              : ________________________________________
19. Provinsi                    : ________________________________________
20. Kode Pos                    : ________________________________________
21. No. Telepon                 : ________________________________________

DATA ANGGOTA KELUARGA:

Anggota 1:
Nama Lengkap                    : ________________________________________
NIK                             : ________________________________________
Hubungan dengan KK              : ________________________________________
Jenis Kelamin                   : [ ] Laki-laki  [ ] Perempuan
Tempat, Tanggal Lahir           : _________________, ___/___/______

Anggota 2:
Nama Lengkap                    : ________________________________________
NIK                             : ________________________________________
Hubungan dengan KK              : ________________________________________
Jenis Kelamin                   : [ ] Laki-laki  [ ] Perempuan
Tempat, Tanggal Lahir           : _________________, ___/___/______

(Tambahkan lembar terpisah jika anggota keluarga lebih dari 2)

DOKUMEN YANG DILAMPIRKAN:
[ ] KTP Kepala Keluarga dan Seluruh Anggota Keluarga
[ ] Kartu Keluarga Lama (jika ada)
[ ] Akta Nikah/Cerai (jika ada)
[ ] Akta Kelahiran Anak
[ ] Surat Keterangan Pindah/Datang (jika ada)
[ ] Surat Pengantar RT/RW


                                    _____________, _____________
                                    Kepala Keluarga,


                                    ________________________`
    },

    'formulir-akta-kelahiran': {
        title: 'Formulir Akta Kelahiran',
        category: 'formulir',
        content: `FORMULIR PENDAFTARAN AKTA KELAHIRAN

DATA ANAK:

1. Nama Lengkap Anak            : ________________________________________
2. Jenis Kelamin                : [ ] Laki-laki  [ ] Perempuan
3. Tempat Dilahirkan            : [ ] RS/RB  [ ] Puskesmas  [ ] Rumah  [ ] Lainnya: ___________
4. Nama Tempat Lahir            : ________________________________________
5. Alamat Tempat Lahir          : ________________________________________
6. Hari Lahir                   : ________________________________________
7. Tanggal Lahir                : _____ / _____ / _________
8. Pukul                        : __________ WIB
9. Jenis Kelahiran              : [ ] Tunggal  [ ] Kembar: ___
10. Kelahiran Ke                : _______
11. Penolong Kelahiran          : [ ] Dokter  [ ] Bidan  [ ] Dukun  [ ] Lainnya: ___________

DATA ORANG TUA:

AYAH:
12. NIK                         : ________________________________________
13. Nama Lengkap                : ________________________________________
14. Tanggal Lahir               : _____ / _____ / _________
15. Umur                        : _______ tahun
16. Pekerjaan                   : ________________________________________
17. Alamat                      : ________________________________________
18. Kewarganegaraan             : [ ] WNI  [ ] WNA
19. Kebangsaan                  : ________________________________________

IBU:
20. NIK                         : ________________________________________
21. Nama Lengkap                : ________________________________________
22. Tanggal Lahir               : _____ / _____ / _________
23. Umur                        : _______ tahun
24. Pekerjaan                   : ________________________________________
25. Alamat                      : ________________________________________
26. Kewarganegaraan             : [ ] WNI  [ ] WNA
27. Kebangsaan                  : ________________________________________

DATA PERKAWINAN ORANG TUA:
28. Tanggal Perkawinan          : _____ / _____ / _________
29. Akta Perkawinan No.         : ________________________________________
30. Tanggal Akta Perkawinan     : _____ / _____ / _________

SAKSI:
Saksi I
Nama                            : ________________________________________
NIK                             : ________________________________________
Umur                            : _______ tahun

Saksi II
Nama                            : ________________________________________
NIK                             : ________________________________________
Umur                            : _______ tahun

DOKUMEN YANG DILAMPIRKAN:
[ ] Surat Keterangan Lahir dari Dokter/Bidan/Rumah Sakit
[ ] KTP Orang Tua
[ ] Kartu Keluarga
[ ] Buku Nikah/Akta Perkawinan Orang Tua
[ ] Surat Pengantar RT/RW


                                    _____________, _____________
                                    Pelapor,


                                    ________________________`
    },

    'surat-kuasa-umum': {
        title: 'Surat Kuasa Umum',
        category: 'surat-kuasa',
        content: `SURAT KUASA

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMBERI_KUASA]
NIK                     : [NIK_PEMBERI_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]

Selanjutnya disebut PEMBERI KUASA

Dengan ini memberikan kuasa kepada:

Nama                    : [NAMA_PENERIMA_KUASA]
NIK                     : [NIK_PENERIMA_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR_PK], [TANGGAL_LAHIR_PK]
Pekerjaan               : [PEKERJAAN_PK]
Alamat                  : [ALAMAT_LENGKAP_PK]

Selanjutnya disebut PENERIMA KUASA

----------------------------------------- KHUSUS -----------------------------------------

Untuk dan atas nama PEMBERI KUASA melakukan hal-hal sebagai berikut:

[URAIAN_KUASA]

Segala tindakan yang dilakukan oleh PENERIMA KUASA sehubungan dengan pelaksanaan kuasa ini merupakan tanggung jawab PEMBERI KUASA sepenuhnya.

Demikian surat kuasa ini dibuat dengan sebenarnya dalam keadaan sehat dan tanpa paksaan dari pihak manapun.


                                                [KOTA], [TANGGAL]

Yang Memberi Kuasa,                             Yang Menerima Kuasa,



[NAMA_PEMBERI_KUASA]                            [NAMA_PENERIMA_KUASA]


Mengetahui,
Ketua RT [NOMOR_RT]


[NAMA_KETUA_RT]`
    },

    'surat-kuasa-pengambilan': {
        title: 'Surat Kuasa Pengambilan',
        category: 'surat-kuasa',
        content: `SURAT KUASA PENGAMBILAN

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMBERI_KUASA]
NIK                     : [NIK_PEMBERI_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]
No. Telepon             : [NOMOR_TELEPON]

Dengan ini memberikan kuasa kepada:

Nama                    : [NAMA_PENERIMA_KUASA]
NIK                     : [NIK_PENERIMA_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR_PK], [TANGGAL_LAHIR_PK]
Pekerjaan               : [PEKERJAAN_PK]
Alamat                  : [ALAMAT_LENGKAP_PK]
No. Telepon             : [NOMOR_TELEPON_PK]

----------------------------------------- KHUSUS -----------------------------------------

Untuk mengambil:
[URAIAN_BARANG/DOKUMEN YANG DIAMBIL]

Di: [TEMPAT_PENGAMBILAN]
Pada tanggal: [TANGGAL_PENGAMBILAN]

Kuasa ini berlaku mulai tanggal [TANGGAL_MULAI] sampai dengan [TANGGAL_BERAKHIR].

Demikian surat kuasa ini dibuat untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]

Yang Memberi Kuasa,                             Yang Menerima Kuasa,



[NAMA_PEMBERI_KUASA]                            [NAMA_PENERIMA_KUASA]
NIK: [NIK_PEMBERI_KUASA]                        NIK: [NIK_PENERIMA_KUASA]`
    },

    'surat-kuasa-jual-beli': {
        title: 'Surat Kuasa Jual Beli',
        category: 'surat-kuasa',
        content: `SURAT KUASA JUAL BELI

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMBERI_KUASA]
NIK                     : [NIK_PEMBERI_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]

Selaku pemilik sah dari:
[URAIAN_OBJEK: Tanah/Rumah/Kendaraan/dll]
Luas/Spesifikasi        : [LUAS/SPESIFIKASI]
Lokasi/No. Polisi       : [LOKASI/NO_POLISI]
Sertifikat/BPKB No.     : [NOMOR_SERTIFIKAT]
Atas Nama               : [NAMA_DI_SERTIFIKAT]

Dengan ini memberikan kuasa penuh kepada:

Nama                    : [NAMA_PENERIMA_KUASA]
NIK                     : [NIK_PENERIMA_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR_PK], [TANGGAL_LAHIR_PK]
Pekerjaan               : [PEKERJAAN_PK]
Alamat                  : [ALAMAT_LENGKAP_PK]

----------------------------------------- KHUSUS -----------------------------------------

Untuk bertindak atas nama Pemberi Kuasa:

1. Menjual objek tersebut di atas dengan harga minimal Rp [HARGA_MINIMAL]
2. Menerima pembayaran dari pembeli
3. Menandatangani perjanjian jual beli
4. Mengurus balik nama sertifikat/BPKB
5. Melakukan segala tindakan yang diperlukan sehubungan dengan transaksi tersebut

Kuasa ini tidak dapat diwakilkan kepada orang lain.

Demikian surat kuasa ini dibuat dalam keadaan sadar dan tanpa paksaan dari pihak manapun.


                                                [KOTA], [TANGGAL]

Yang Memberi Kuasa,                             Yang Menerima Kuasa,
Materai Rp 10.000


[NAMA_PEMBERI_KUASA]                            [NAMA_PENERIMA_KUASA]


Mengetahui,
[JABATAN_SAKSI]


[NAMA_SAKSI]`
    },

    'surat-kuasa-hukum': {
        title: 'Surat Kuasa Hukum',
        category: 'surat-kuasa',
        content: `SURAT KUASA KHUSUS

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMBERI_KUASA]
NIK                     : [NIK_PEMBERI_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]

Selanjutnya disebut sebagai "PEMBERI KUASA"

Dengan ini memberikan kuasa kepada:

Nama                    : [NAMA_PENGACARA]
Profesi                 : Advokat/Pengacara
Alamat Kantor           : [ALAMAT_KANTOR]
No. Izin Advokat        : [NOMOR_IZIN]

Selanjutnya disebut sebagai "PENERIMA KUASA"

----------------------------------------- KHUSUS -----------------------------------------

Untuk dan atas nama PEMBERI KUASA:

1. Bertindak sebagai kuasa hukum dalam perkara:
   - Jenis Perkara      : [JENIS_PERKARA]
   - Nomor Perkara      : [NOMOR_PERKARA]
   - Para Pihak         : [PARA_PIHAK]
   - Pengadilan         : [NAMA_PENGADILAN]

2. Melakukan tindakan hukum:
   - Mengajukan gugatan/permohonan
   - Menghadiri persidangan
   - Mengajukan bukti-bukti dan saksi
   - Mengajukan banding, kasasi, atau peninjauan kembali
   - Menerima putusan
   - Melakukan tindakan hukum lain yang diperlukan

3. Menandatangani segala surat dan dokumen yang berkaitan dengan perkara tersebut

Kuasa ini berlaku sejak tanggal ditandatangani sampai perkara selesai.

Segala tindakan yang dilakukan PENERIMA KUASA merupakan tanggung jawab PEMBERI KUASA.


                                                [KOTA], [TANGGAL]
                                                Materai Rp 10.000

Yang Memberi Kuasa,                             Yang Menerima Kuasa,



[NAMA_PEMBERI_KUASA]                            [NAMA_PENGACARA]
                                                No. Izin: [NOMOR_IZIN]`
    },

    'surat-kuasa-bank': {
        title: 'Surat Kuasa Bank',
        category: 'surat-kuasa',
        content: `SURAT KUASA

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMBERI_KUASA]
NIK                     : [NIK_PEMBERI_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Alamat                  : [ALAMAT_LENGKAP]
No. Telepon             : [NOMOR_TELEPON]

Sebagai pemegang rekening:
Nama Bank               : [NAMA_BANK]
Nomor Rekening          : [NOMOR_REKENING]
Atas Nama               : [NAMA_PEMILIK_REKENING]

Dengan ini memberikan kuasa kepada:

Nama                    : [NAMA_PENERIMA_KUASA]
NIK                     : [NIK_PENERIMA_KUASA]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR_PK], [TANGGAL_LAHIR_PK]
Alamat                  : [ALAMAT_LENGKAP_PK]
No. Telepon             : [NOMOR_TELEPON_PK]

----------------------------------------- KHUSUS -----------------------------------------

Untuk melakukan transaksi perbankan sebagai berikut:

[ ] Penarikan uang tunai
[ ] Transfer antar rekening
[ ] Pembukaan/penutupan rekening
[ ] Perubahan data rekening
[ ] Pengambilan buku cek/giro
[ ] Lainnya: [URAIAN_LAIN]

Dengan ketentuan:
- Maksimal transaksi per hari: Rp [JUMLAH_MAKSIMAL]
- Berlaku dari tanggal [TANGGAL_MULAI] s/d [TANGGAL_BERAKHIR]

Kuasa ini tidak dapat diwakilkan kepada pihak lain.

Segala tindakan yang dilakukan oleh PENERIMA KUASA merupakan tanggung jawab penuh PEMBERI KUASA.


                                                [KOTA], [TANGGAL]
                                                Materai Rp 10.000

Yang Memberi Kuasa,                             Yang Menerima Kuasa,



[NAMA_PEMBERI_KUASA]                            [NAMA_PENERIMA_KUASA]`
    },

    'surat-pengantar-rt-rw': {
        title: 'Surat Pengantar RT/RW',
        category: 'surat-pengantar',
        content: `SURAT PENGANTAR RT/RW
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini Ketua RT [NOMOR_RT] / RW [NOMOR_RW] Kelurahan [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA], dengan ini menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Agama                   : [AGAMA]
Pekerjaan               : [PEKERJAAN]
Status Perkawinan       : [STATUS_KAWIN]
Alamat                  : [ALAMAT_LENGKAP]

Adalah benar warga kami dan berdomisili di alamat tersebut di atas.

Surat pengantar ini dibuat untuk keperluan:
[KEPERLUAN]

Di: [TUJUAN_SURAT]

Demikian surat pengantar ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]

Mengetahui,                                     Yang Bersangkutan,
Ketua RT [NOMOR_RT]


[NAMA_KETUA_RT]                                 [NAMA_LENGKAP]`
    },

    'surat-pengantar-kelurahan': {
        title: 'Surat Pengantar Kelurahan',
        category: 'surat-pengantar',
        content: `PEMERINTAH [NAMA_KOTA]
KECAMATAN [NAMA_KECAMATAN]
KELURAHAN [NAMA_KELURAHAN]

SURAT PENGANTAR
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini Lurah [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA], menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Nomor KK                : [NOMOR_KK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Agama                   : [AGAMA]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]
                          RT [NOMOR_RT] / RW [NOMOR_RW]
                          Kelurahan [NAMA_KELURAHAN]
                          Kecamatan [NAMA_KECAMATAN]

Adalah benar penduduk Kelurahan [NAMA_KELURAHAN].

Surat pengantar ini diberikan kepada yang bersangkutan untuk keperluan:
[KEPERLUAN]

Demikian surat pengantar ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                Lurah [NAMA_KELURAHAN]


                                                [NAMA_LURAH]
                                                NIP. [NIP_LURAH]`
    },

    'surat-pengantar-instansi': {
        title: 'Surat Pengantar Instansi',
        category: 'surat-pengantar',
        content: `[NAMA_INSTANSI/PERUSAHAAN]
[ALAMAT_INSTANSI]
Telp: [NOMOR_TELEPON] | Email: [EMAIL]

SURAT PENGANTAR
Nomor: [NOMOR_SURAT]

Kepada Yth.
[NAMA_PEJABAT_TUJUAN]
[JABATAN_TUJUAN]
[NAMA_INSTANSI_TUJUAN]
Di [KOTA_TUJUAN]

Dengan hormat,

Bersama ini kami sampaikan bahwa:

Nama                    : [NAMA_LENGKAP]
Jabatan                 : [JABATAN]
NIK/ID Karyawan         : [NIK/ID]
Instansi                : [NAMA_INSTANSI]

Akan melakukan:
[URAIAN_KEGIATAN]

Di: [TEMPAT_KEGIATAN]
Pada: [WAKTU_KEGIATAN]

Maksud dan Tujuan:
[MAKSUD_DAN_TUJUAN]

Atas perhatian dan kerja sama yang baik, kami ucapkan terima kasih.


                                                [KOTA], [TANGGAL]
                                                [JABATAN_PENANDATANGAN]


                                                [NAMA_PENANDATANGAN]
                                                NIP/NIK: [NIP]`
    },

    'surat-pengantar-sekolah': {
        title: 'Surat Pengantar Sekolah',
        category: 'surat-pengantar',
        content: `[NAMA_SEKOLAH]
[ALAMAT_SEKOLAH]
Telp: [NOMOR_TELEPON] | Email: [EMAIL]

SURAT PENGANTAR
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_KEPALA_SEKOLAH]
Jabatan                 : Kepala [NAMA_SEKOLAH]
NIP                     : [NIP_KEPALA_SEKOLAH]

Dengan ini menerangkan bahwa:

Nama                    : [NAMA_SISWA]
NIS/NISN                : [NOMOR_NIS]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Kelas                   : [KELAS]
Alamat                  : [ALAMAT_SISWA]

Adalah benar siswa/siswi [NAMA_SEKOLAH].

Surat pengantar ini diberikan kepada yang bersangkutan untuk keperluan:
[KEPERLUAN]

Di: [TUJUAN]

Demikian surat pengantar ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
                                                Kepala [NAMA_SEKOLAH]


                                                [NAMA_KEPALA_SEKOLAH]
                                                NIP. [NIP_KEPALA_SEKOLAH]`
    },

    'surat-pengantar-skck': {
        title: 'Surat Pengantar SKCK',
        category: 'surat-pengantar',
        content: `SURAT PENGANTAR
Untuk Pembuatan Surat Keterangan Catatan Kepolisian (SKCK)
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini Lurah [NAMA_KELURAHAN], Kecamatan [NAMA_KECAMATAN], [NAMA_KOTA], menerangkan bahwa:

Nama                    : [NAMA_LENGKAP]
NIK                     : [NOMOR_NIK]
Nomor KK                : [NOMOR_KK]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Jenis Kelamin           : [JENIS_KELAMIN]
Agama                   : [AGAMA]
Pekerjaan               : [PEKERJAAN]
Alamat                  : [ALAMAT_LENGKAP]

Adalah benar penduduk Kelurahan [NAMA_KELURAHAN] dan sepanjang pengetahuan kami yang bersangkutan berkelakuan baik.

Surat pengantar ini dibuat untuk keperluan pembuatan SKCK guna:
[KEPERLUAN_SKCK]

Demikian surat pengantar ini dibuat dengan sebenarnya untuk dapat dipergunakan sebagaimana mestinya.


                                                [KOTA], [TANGGAL]
Mengetahui,                                     Lurah [NAMA_KELURAHAN]
Ketua RT [NOMOR_RT]


[NAMA_KETUA_RT]                                 [NAMA_LURAH]
                                                NIP. [NIP_LURAH]`
    },

    'surat-pengantar-umum': {
        title: 'Surat Pengantar Umum',
        category: 'surat-pengantar',
        content: `SURAT PENGANTAR
Nomor: [NOMOR_SURAT]

Yang bertanda tangan di bawah ini:

Nama                    : [NAMA_PEMBERI_PENGANTAR]
Jabatan                 : [JABATAN]
Instansi/Organisasi     : [NAMA_INSTANSI]

Dengan ini memberikan pengantar kepada:

Nama                    : [NAMA_LENGKAP]
NIK/NIM/ID              : [NOMOR_IDENTITAS]
Tempat, Tanggal Lahir   : [TEMPAT_LAHIR], [TANGGAL_LAHIR]
Pekerjaan/Status        : [PEKERJAAN/STATUS]
Alamat                  : [ALAMAT_LENGKAP]

Untuk keperluan:
[KEPERLUAN]

Di: [TUJUAN]

Demikian surat pengantar ini dibuat, atas perhatian dan kerja sama yang baik kami ucapkan terima kasih.


                                                [KOTA], [TANGGAL]


                                                [NAMA_PEMBERI_PENGANTAR]
                                                [JABATAN]`
    },

    'formulir-bpjs-kesehatan': {
        title: 'Formulir BPJS Kesehatan',
        category: 'formulir',
        content: `FORMULIR PENDAFTARAN PESERTA BPJS KESEHATAN

DATA PESERTA:

1. NIK                          : ________________________________________
2. Nama Lengkap                 : ________________________________________
3. Nama Ibu Kandung             : ________________________________________
4. Tempat Lahir                 : ________________________________________
5. Tanggal Lahir                : _____ / _____ / _________
6. Jenis Kelamin                : [ ] Laki-laki  [ ] Perempuan
7. Golongan Darah               : [ ] A  [ ] B  [ ] AB  [ ] O
8. Status Perkawinan            : [ ] Belum Kawin  [ ] Kawin  [ ] Cerai
9. Agama                        : ________________________________________
10. Pendidikan Terakhir         : ________________________________________
11. Pekerjaan                   : ________________________________________
12. No. Telepon/HP              : ________________________________________
13. Email                       : ________________________________________

ALAMAT:

14. Alamat Lengkap              : ________________________________________
                                  ________________________________________
15. RT / RW                     : ______ / ______
16. Kelurahan/Desa              : ________________________________________
17. Kecamatan                   : ________________________________________
18. Kabupaten/Kota              : ________________________________________
19. Provinsi                    : ________________________________________
20. Kode Pos                    : ________________________________________

JENIS KEPESERTAAN:

[ ] Penerima Bantuan Iuran (PBI)
[ ] Pekerja Penerima Upah (PPU)
[ ] Pekerja Bukan Penerima Upah (PBPU)
[ ] Bukan Pekerja (BP)

KELAS PERAWATAN:
[ ] Kelas I (Rp 150.000/bulan)
[ ] Kelas II (Rp 100.000/bulan)
[ ] Kelas III (Rp 42.000/bulan)

FASKES TINGKAT I (PILIH SALAH SATU):
Nama Faskes                     : ________________________________________
Alamat Faskes                   : ________________________________________

ANGGOTA KELUARGA YANG DIDAFTARKAN:

1. Nama                         : ________________________________________
   NIK                          : ________________________________________
   Hubungan Keluarga            : ________________________________________
   Tanggal Lahir                : _____ / _____ / _________

2. Nama                         : ________________________________________
   NIK                          : ________________________________________
   Hubungan Keluarga            : ________________________________________
   Tanggal Lahir                : _____ / _____ / _________

DOKUMEN YANG DILAMPIRKAN:
[ ] Fotocopy KTP
[ ] Fotocopy Kartu Keluarga
[ ] Pas Foto 3x4 (2 lembar)
[ ] Dokumen pendukung lainnya

PERNYATAAN:
Saya menyatakan bahwa data yang saya isikan adalah benar dan bersedia memenuhi ketentuan yang berlaku.


                                    _____________, _____________
                                    Pendaftar,


                                    ________________________`
    },

    'formulir-pendaftaran-npwp': {
        title: 'Formulir Pendaftaran NPWP',
        category: 'formulir',
        content: `FORMULIR PENDAFTARAN NPWP
WAJIB PAJAK ORANG PRIBADI

DATA WAJIB PAJAK:

1. NIK                          : ________________________________________
2. Nama Lengkap                 : ________________________________________
3. Tempat Lahir                 : ________________________________________
4. Tanggal Lahir                : _____ / _____ / _________
5. Jenis Kelamin                : [ ] Laki-laki  [ ] Perempuan
6. Status Perkawinan            : [ ] TK  [ ] K/0  [ ] K/1  [ ] K/2  [ ] K/3
7. Kebangsaan                   : [ ] WNI  [ ] WNA
8. No. Telepon/HP               : ________________________________________
9. Email                        : ________________________________________

ALAMAT DOMISILI:

10. Alamat Lengkap              : ________________________________________
                                  ________________________________________
11. RT / RW                     : ______ / ______
12. Kelurahan/Desa              : ________________________________________
13. Kecamatan                   : ________________________________________
14. Kabupaten/Kota              : ________________________________________
15. Provinsi                    : ________________________________________
16. Kode Pos                    : ________________________________________

DATA PEKERJAAN:

17. Pekerjaan                   : ________________________________________
18. Nama Perusahaan/Instansi    : ________________________________________
19. NPWP Perusahaan             : ________________________________________
20. Jabatan                     : ________________________________________
21. Alamat Perusahaan           : ________________________________________

SUMBER PENGHASILAN:

22. Gaji/Upah                   : Rp ______________________________________
23. Usaha/Pekerjaan Bebas       : Rp ______________________________________
24. Lain-lain                   : Rp ______________________________________

KETERANGAN TAMBAHAN:

25. NPWP Istri/Suami (jika ada) : ________________________________________
26. Nama Istri/Suami            : ________________________________________

DOKUMEN YANG DILAMPIRKAN:
[ ] Fotocopy KTP
[ ] Fotocopy Kartu Keluarga
[ ] Fotocopy Surat Keterangan Kerja (jika karyawan)
[ ] Fotocopy SIUP/TDP (jika wiraswasta)
[ ] Pas Foto 3x4 (1 lembar)

PERNYATAAN:
Dengan ini saya menyatakan bahwa data yang telah saya isikan adalah benar, lengkap, dan jelas.


                                    _____________, _____________
                                    Pemohon,


                                    ________________________
                                    Nama Lengkap`
    },

    'formulir-pendaftaran-sim': {
        title: 'Formulir Pendaftaran SIM',
        category: 'formulir',
        content: `FORMULIR PERMOHONAN SURAT IZIN MENGEMUDI (SIM)

JENIS PERMOHONAN:
[ ] SIM Baru
[ ] Perpanjangan SIM
[ ] SIM Hilang/Rusak
[ ] Peningkatan SIM

JENIS SIM YANG DIMOHONKAN:
[ ] SIM A (Mobil)
[ ] SIM A Umum
[ ] SIM B I (Mobil dengan kapasitas > 8 orang)
[ ] SIM B II (Mobil dengan berat > 3.500 kg)
[ ] SIM C (Motor)
[ ] SIM D (Kendaraan khusus seperti traktor)

DATA PEMOHON:

1. NIK                          : ________________________________________
2. Nama Lengkap                 : ________________________________________
3. Tempat Lahir                 : ________________________________________
4. Tanggal Lahir                : _____ / _____ / _________
5. Jenis Kelamin                : [ ] Laki-laki  [ ] Perempuan
6. Agama                        : ________________________________________
7. Pekerjaan                    : ________________________________________
8. No. Telepon/HP               : ________________________________________

CIRI-CIRI FISIK:

9. Golongan Darah               : [ ] A  [ ] B  [ ] AB  [ ] O
10. Tinggi Badan                : _______ cm
11. Berat Badan                 : _______ kg
12. Warna Rambut                : ________________________________________
13. Warna Kulit                 : ________________________________________

ALAMAT:

14. Alamat Lengkap              : ________________________________________
                                  ________________________________________
15. RT / RW                     : ______ / ______
16. Kelurahan/Desa              : ________________________________________
17. Kecamatan                   : ________________________________________
18. Kabupaten/Kota              : ________________________________________
19. Provinsi                    : ________________________________________
20. Kode Pos                    : ________________________________________

DATA SIM LAMA (JIKA PERPANJANGAN):
21. No. SIM Lama                : ________________________________________
22. Masa Berlaku                : _____ / _____ / _________

DOKUMEN YANG DILAMPIRKAN:
[ ] Fotocopy KTP
[ ] Fotocopy Kartu Keluarga
[ ] Surat Keterangan Sehat dari Dokter
[ ] Pas Foto 4x6 (5 lembar) background merah
[ ] SIM Lama (jika perpanjangan)
[ ] Surat Kehilangan dari Polisi (jika hilang)

PERNYATAAN:
Saya menyatakan bahwa data yang saya isikan adalah benar dan bersedia mengikuti ujian sesuai ketentuan yang berlaku.


                                    _____________, _____________
                                    Pemohon,


                                    ________________________
                                    Nama Lengkap`
    }
};

function generateDocument(templateId) {
    const template = documentTemplates[templateId];
    if (!template) {
        alert('Template tidak ditemukan!');
        return;
    }

    const content = template.content;
    const title = template.title;

    const blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
    const url = window.URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `${title.replace(/\s+/g, '_')}.txt`;
    document.body.appendChild(a);
    a.click();
    document.body.removeChild(a);
    window.URL.revokeObjectURL(url);
}

function showPreview(templateId) {
    const template = documentTemplates[templateId];
    if (!template) {
        alert('Template tidak ditemukan!');
        return;
    }

    const modal = document.createElement('div');
    modal.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0,0,0,0.8);
        display: flex;
        align-items: center;
        justify-content: center;
        z-index: 10000;
        padding: 20px;
    `;

    const modalContent = document.createElement('div');
    modalContent.style.cssText = `
        background: white;
        border-radius: 12px;
        max-width: 800px;
        width: 100%;
        max-height: 90vh;
        overflow-y: auto;
        padding: 40px;
        position: relative;
    `;

    const closeBtn = document.createElement('button');
    closeBtn.innerHTML = '✕';
    closeBtn.style.cssText = `
        position: absolute;
        top: 20px;
        right: 20px;
        background: #ef4444;
        color: white;
        border: none;
        width: 40px;
        height: 40px;
        border-radius: 50%;
        cursor: pointer;
        font-size: 20px;
        font-weight: bold;
    `;
    closeBtn.onclick = () => document.body.removeChild(modal);

    const title = document.createElement('h2');
    title.textContent = template.title;
    title.style.cssText = `
        margin-top: 0;
        color: #0B3C5D;
        margin-bottom: 20px;
    `;

    const previewContent = document.createElement('pre');
    previewContent.textContent = template.content;
    previewContent.style.cssText = `
        background: #f8fafc;
        padding: 20px;
        border-radius: 8px;
        white-space: pre-wrap;
        font-family: 'Courier New', monospace;
        font-size: 12px;
        line-height: 1.6;
        overflow-x: auto;
    `;

    const downloadBtn = document.createElement('button');
    downloadBtn.textContent = '📥 Download Template';
    downloadBtn.style.cssText = `
        background: linear-gradient(135deg, #0B3C5D 0%, #164863 100%);
        color: white;
        border: none;
        padding: 12px 24px;
        border-radius: 8px;
        font-size: 16px;
        font-weight: 600;
        cursor: pointer;
        margin-top: 20px;
        width: 100%;
    `;
    downloadBtn.onclick = () => {
        generateDocument(templateId);
        document.body.removeChild(modal);
    };

    modalContent.appendChild(closeBtn);
    modalContent.appendChild(title);
    modalContent.appendChild(previewContent);
    modalContent.appendChild(downloadBtn);
    modal.appendChild(modalContent);
    document.body.appendChild(modal);

    modal.onclick = (e) => {
        if (e.target === modal) {
            document.body.removeChild(modal);
        }
    };
}

function filterDocs(category) {
    const allSections = document.querySelectorAll('.category-section');
    const allTabs = document.querySelectorAll('.filter-tab');

    allTabs.forEach(tab => tab.classList.remove('active'));
    event.target.classList.add('active');

    if (category === 'all') {
        allSections.forEach(section => section.style.display = 'block');
    } else {
        allSections.forEach(section => {
            if (section.dataset.category === category) {
                section.style.display = 'block';
            } else {
                section.style.display = 'none';
            }
        });
    }
}

document.addEventListener('DOMContentLoaded', function() {
    const downloadButtons = document.querySelectorAll('.btn-download');
    const previewButtons = document.querySelectorAll('.btn-preview');

    downloadButtons.forEach((btn, index) => {
        const card = btn.closest('.document-card');
        const title = card.querySelector('h4').textContent.trim();
        const templateId = title.toLowerCase()
            .replace(/\s+/g, '-')
            .replace(/\(|\)/g, '')
            .replace(/\//g, '-');

        btn.onclick = () => {
            if (documentTemplates[templateId]) {
                generateDocument(templateId);
            } else {
                alert('Template akan segera tersedia!');
            }
        };
    });

    previewButtons.forEach((btn, index) => {
        const card = btn.closest('.document-card');
        const title = card.querySelector('h4').textContent.trim();
        const templateId = title.toLowerCase()
            .replace(/\s+/g, '-')
            .replace(/\(|\)/g, '')
            .replace(/\//g, '-');

        btn.onclick = () => {
            if (documentTemplates[templateId]) {
                showPreview(templateId);
            } else {
                alert('Preview akan segera tersedia!');
            }
        };
    });

    const searchInput = document.getElementById('docSearch');
    if (searchInput) {
        searchInput.addEventListener('input', function(e) {
            const searchTerm = e.target.value.toLowerCase();
            const allCards = document.querySelectorAll('.document-card');

            allCards.forEach(card => {
                const title = card.querySelector('h4').textContent.toLowerCase();
                const description = card.querySelector('.description').textContent.toLowerCase();

                if (title.includes(searchTerm) || description.includes(searchTerm)) {
                    card.style.display = 'block';
                } else {
                    card.style.display = 'none';
                }
            });
        });
    }
});
