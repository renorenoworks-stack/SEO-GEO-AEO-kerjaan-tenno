# Artikel SEO, GEO dan AEO

Tulis satu artikel dari satu topik. Gunakan bahasa Indonesia secara bawaan atau tentukan bahasa, dialek, pembaca dan tujuan. Panduan ini meliputi riset, penulisan, verifikasi, penyuntingan, dan pemeriksaan akhir.

## Mulai dengan satu perintah

Jika skill sudah tersedia di ChatGPT, coba salah satu perintah ini.

```text
$artikel-seo-geo-aeo Cara membuat kalender konten untuk usaha rumahan.
```

```text
$artikel-seo-geo-aeo ARTIKEL SAJA. Cara memilih buku bacaan untuk kelas 3 SD. Tulis 600–800 kata untuk orang tua, hangat dan praktis.
```

```text
$artikel-seo-geo-aeo LENGKAP. Tulis panduan membandingkan dua penawaran cetak buku untuk penerbit pemula. Bahasa Indonesia, sertakan tabel contoh.
```

```text
$artikel-seo-geo-aeo HUMANISASI. Rapikan draf yang saya lampirkan dalam Australian English. Pertahankan heading, angka, sumber dan CTA.
```

Jika memakai asisten dengan akses GitHub, berikan perintah berikut dan ganti topiknya.

```text
Baca SKILL.md dan berkas rujukan yang dibutuhkan dari repo GitHub renorenoworks-stack/SEO-GEO-AEO-kerjaan-tenno lalu jalankan untuk topik cara memilih percetakan buku.
```

Jika asisten tidak bisa membuka GitHub, salin [master prompt mandiri](references/master-prompt.md) lalu tambahkan topik. Pengguna cukup memilih satu cara. Menyimpan berkas di GitHub tidak dengan sendirinya menjalankan penulisan atau menerbitkan artikel.

## Pilih hasil

| Panggilan | Yang diterima |
|---|---|
| Topik saja atau ARTIKEL | Satu naskah, metadata singkat dan rujukan relevan |
| ARTIKEL SAJA | Isi bersih dengan atribusi yang diperlukan, tanpa laporan |
| LENGKAP | 31 bagian, termasuk naskah di nomor 21 dan pemeriksaan 20 aspek di nomor 31 |
| RISET atau BRIEF | Peta keyword, intent, bukti, kompetitor, peluang dan kerangka |
| AUDIT atau REFRESH | Hasil pemeriksaan atau pembaruan halaman lama sesuai perintah |
| HUMANISASI, PROOFREAD atau EDIT TERBATAS | Suntingan sesuai batas yang ditentukan dengan fakta dan bagian terkunci tetap terjaga |
| BILINGUAL | Dua versi lokal untuk satu topik, fakta sama, bahasa dan metadata disesuaikan |
| KALENDER atau ANTREAN | Rencana mingguan, ID topik, URL pemilik, prioritas, cadangan dan prompt sesuai permintaan |
| R4 → I1 → C2 → O1 | Dari seed keyword ke intent, nilai tambah dan kerangka |
| PROMPT 17 atau PROMPT 20 | Audit kelayakan rujukan GEO atau produksi satu artikel dari brief |

## Isi panduan

| Berkas | Kegunaan |
|---|---|
| [SKILL.md](SKILL.md) | Titik masuk dan cara memilih alur |
| [Master prompt](references/master-prompt.md) | 14 tahap kerja, rubrik 20 kriteria, urutan 31 hasil |
| [Riset dan sumber](references/riset.md) | Hasil pencarian, kompetitor, keyword, bukti, risiko duplikasi dan keputusan halaman |
| [Redaksi](references/redaksi.md) | Bahasa Indonesia dan Inggris Australia, contoh, aturan edit terbatas |
| [Jenis halaman dan format](references/format.md) | Panduan, perbandingan, layanan, organisasi, situs bilingual dan format serah terima |
| [Strategi](references/strategi.md) | Arsitektur topik, prioritas, kalender, antrean, audit situs dan backlink |
| [Publikasi dan evaluasi](references/publikasi.md) | SEO halaman, tautan, gambar, schema, canonical, hreflang dan evaluasi 30/60/90 hari |
| [35 perintah](references/perintah.md) | Riset hingga pemeriksaan akhir serta pekerjaan klien terkait artikel |
| [Alur buku dan artikel](references/buku.md) | Adaptasi fungsi 0–32 untuk riset panjang, penulisan bab, artikel turunan dan penelaahan |
| [Brief opsional](assets/brief.md) | Isian untuk pengarahan lebih spesifik, penyerahan atau revisi |
| [Daftar sumber](assets/sumber.csv) | Tempat untuk menambahkan rujukan publik per proyek |

## Sumber dan batas pemeriksaan

Kirim rujukan bersama perintah atau gunakan daftar proyek. Daftar awal hanya memuat nama kolom. Gunakan satu baris per rujukan dan status `aktif`, `tinjau` atau `arsip`. Jika daftar kosong, asisten tetap bisa menggunakan sumber yang diizinkan. Jika ingin membatasi bahan, tulis “gunakan hanya lampiran ini, tanpa pencarian web”.

Repo ini publik. Hindari data klien rahasia, dokumen internal, akses privat, data pribadi, token atau URL bertanda tangan. Simpan bahan sensitif di ruang privat yang sesuai. Tautan praktik editorial pada panduan publikasi terpisah dari daftar sumber klien.

Saat sumber terbatas, hasil pencarian, posisi, volume, KD, tautan dan penilaian yang belum didukung bukti ditandai. Asisten dapat menyarankan menggabungkan, memperbarui, atau menunda halaman untuk mencegah duplikasi. Target 8/10 per aspek adalah standar penyuntingan internal. Visibilitas, sitasi AI dan konversi tidak dijamin.

## Pemeriksaan opsional untuk pengguna teknis

Jalankan dari direktori utama dengan Python 3.9 atau lebih baru. Pemeriksaan lokal tidak membutuhkan paket tambahan. Gunakan naskah Markdown satu bahasa tanpa metadata, dengan judul utama bertanda `#`.

```bash
python3 scripts/periksa.py naskah.md
python3 scripts/periksa.py naskah.md --kunci petikan.txt
python3 -m unittest discover -s tests -v
```

[Pemeriksa](scripts/periksa.py) memeriksa pola judul, tautan kosong, kolom tabel, penanda kerja dan keberadaan petikan yang dikunci. Kode keluar 0 menandakan tidak ada kesalahan mekanis yang terdeteksi, 1 berarti ada koreksi, dan 2 menandakan masalah masukan. Peringatan gaya tetap perlu pertimbangan editor. Pemeriksa tidak mengunjungi URL, membaca kebenaran fakta, atau memprediksi ranking.
