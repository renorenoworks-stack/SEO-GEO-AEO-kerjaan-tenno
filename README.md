# Artikel SEO, GEO dan AEO

Gunakan [SKILL.md](SKILL.md) untuk seluruh pekerjaan editorial. Semua panduan, perintah dan data sumber ada di satu berkas.

[Master Prompt Lengkap](SKILL.md#master-prompt-lengkap) · [Panduan Humanisasi](SKILL.md#panduan-humanisasi) · [35 Perintah Khusus](SKILL.md#35-perintah-khusus) · [Daftar Sumber](SKILL.md#daftar-sumber)

## Mulai di ChatGPT

Jika skill terpasang, kirim perintah ini untuk melihat menu.

```text
$artikel-seo-geo-aeo MENU
```

Untuk langsung menulis, cukup tambahkan topik. Bahasa bawaan adalah bahasa Indonesia. Sebutkan bahasa dan pasar bila memerlukan versi lain.

```text
$artikel-seo-geo-aeo Cara membandingkan dua penawaran cetak buku
```

Jika menggunakan asisten yang memiliki akses GitHub, ganti bagian setelah nama repo sesuai kebutuhan.

```text
Baca SKILL.md di GitHub renorenoworks-stack/SEO-GEO-AEO-kerjaan-tenno dan jalankan R4 → I1 → O1 untuk topik kelas menjahit pemula.
```

Tanpa akses ke repo, gunakan salinan `SKILL.md` atau salin bagian [Master Prompt Lengkap](SKILL.md#master-prompt-lengkap) sampai akhir subbagian Permintaan dan tambahkan topik. Perintah dikirim lewat chat. Artikel hanya diterbitkan atas instruksi terpisah.

## Pilih perintah

Tambahkan perintah setelah `$artikel-seo-geo-aeo`. Lihat [menu dan contoh](SKILL.md#cara-memanggil) untuk membedakan permintaan panduan dengan tugas penulisan.

| Tujuan | Perintah |
|---|---|
| Membuka panduan | `MASTER PROMPT LENGKAP`, `PANDUAN HUMANISASI`, `35 PERINTAH KHUSUS`, `DAFTAR SUMBER` |
| Melihat semua pilihan | `MENU` atau `DAFTAR COMMAND`, serta `DAFTAR PROMPT` untuk semua nomor |
| Menyiapkan artikel | [RISET](SKILL.md#riset-dan-verifikasi), [BRIEF](SKILL.md#format-artikel), [TEMPLATE BRIEF](SKILL.md#brief-satu-artikel) |
| Memilih hasil | `ARTIKEL`, `ARTIKEL SAJA`, [LENGKAP dengan 31 komponen](SKILL.md#31-komponen-hasil-lengkap), `BILINGUAL`, `FILE` |
| Menyunting dan memeriksa | `HUMANISASI`, `PROOFREAD`, `EDIT TERBATAS`, `AUDIT`, `REFRESH` |
| Mengatur produksi | [KALENDER, ANTREAN dan JALANKAN ID](SKILL.md#strategi-dan-kalender) |
| Menjalankan satu atau beberapa tahap | [R1–R5](SKILL.md#riset), [I1–I3, C1–C3, O1–O3](SKILL.md#intent-kompetitor-dan-kerangka), [W1–W5, E1–E5](SKILL.md#penulisan-dan-penyuntingan), [S1–S3, F1–F3](SKILL.md#seo-dan-pemeriksaan-akhir), [CL1–CL5](SKILL.md#pekerjaan-klien-terkait-konten) |
| Mengerjakan buku, riset panjang atau artikel turunan | [PROMPT 0–32](SKILL.md#buku-dan-artikel-turunan), misalnya `PROMPT 17` untuk audit GEO atau `PROMPT 20` untuk menulis artikel |

## Contoh siap salin

```text
$artikel-seo-geo-aeo ARTIKEL SAJA. Cara memilih buku bacaan untuk kelas 3 SD. Tulis 600–800 kata untuk orang tua.
```

```text
$artikel-seo-geo-aeo LENGKAP. Tulis panduan membandingkan dua penawaran cetak buku untuk penerbit pemula. Sertakan tabel contoh.
```

```text
$artikel-seo-geo-aeo HUMANISASI. Rapikan draf terlampir dalam Australian English. Pertahankan heading, angka, sumber dan CTA.
```

```text
$artikel-seo-geo-aeo R4 → I1 → C2 → O1. Bahas kelas menjahit untuk pemula. Tampilkan kerangka akhirnya saja.
```

## Mengelola sumber

Kirim rujukan bersama permintaan atau masukkan URL publik ke [blok CSV dalam SKILL.md](SKILL.md#sumber-proyek). Gunakan satu baris per sumber dan cakupan, dengan status `aktif`, `tinjau` atau `arsip`. Pisahkan [rujukan editorial](SKILL.md#rujukan-editorial) dari data proyek. Jika daftar proyek kosong, riset masih bisa dilakukan sesuai izin. Untuk membatasi bahan, tulis “gunakan hanya lampiran ini, tanpa pencarian web”.

Repo ini publik. Simpan bahan privat, data pribadi, token dan URL bertanda tangan di ruang privat. Hindari mengunggahnya ke repo ini.

Untuk [pemeriksaan sebelum dan sesudah tayang](SKILL.md#publikasi-dan-evaluasi), tandai data yang belum bisa diverifikasi. Target 8/10 per aspek adalah standar penyuntingan internal. Visibilitas, sitasi AI dan konversi tidak dijamin.

## Pemeriksaan opsional untuk pengguna teknis

Jalankan dari direktori utama dengan Python 3.9 atau lebih baru. Pemeriksaan lokal tidak membutuhkan paket tambahan. Gunakan naskah Markdown satu bahasa tanpa metadata, dengan judul utama bertanda `#`.

```bash
python3 scripts/periksa.py naskah.md
python3 scripts/periksa.py naskah.md --kunci petikan.txt
python3 -m unittest discover -s tests -v
```

[Pemeriksa](scripts/periksa.py) memeriksa pola judul, tautan kosong, kolom tabel, penanda kerja dan keberadaan petikan yang dikunci. Kode keluar 0 menandakan tidak ada kesalahan mekanis yang terdeteksi, 1 berarti ada koreksi, dan 2 menandakan masalah masukan. Peringatan gaya tetap perlu pertimbangan editor. Pemeriksa tidak mengunjungi URL, membaca kebenaran fakta, atau memprediksi ranking.
