# Pemeriksaan halaman, pemasangan dan pengukuran

## Peta penempatan

| Lokasi | Yang harus dilakukan | Yang harus dicek |
|---|---|---|
| Title tag | Jelaskan subjek dan pembeda secara spesifik. Tempatkan topik utama sedini mungkin jika wajar. | Unik, natural dan tepat untuk bahasa serta intent. Judul hasil pencarian dapat berubah. |
| H1 | Pilih satu judul utama yang tampak jelas untuk naskah. | Makna selaras dengan title tag dan jawaban. Hindari janji yang tidak dipenuhi. |
| Paragraf pembuka | Jawab masalah utama dengan batas yang penting. | Apakah topik dan jawaban jelas di layar pertama? |
| H2 dan H3 | Urutkan berdasarkan keputusan atau pertanyaan turunan pembaca. | Apakah bagian tersebut punya isi berbeda dan kalimat pembuka yang berguna? |
| Teks, daftar dan tabel | Hubungkan istilah, pelaku, lokasi, sebab dan akibat. | Klaim terukur punya sumber dekat angka, definisi, satuan dan pengecualian. |
| FAQ dan CTA | Jawab pertanyaan yang tersisa, beri satu langkah lanjutan. | Cek manfaat, duplikasi dan tujuan tombol atau kontak. |
| Meta description | Ringkas jawaban dan alasan membuka halaman secara akurat. | Periksa tampilan singkat di seluler. Google bisa menggunakan isi halaman lain sebagai cuplikan. |
| Slug | Gunakan kata deskriptif singkat, huruf kecil, tanda hubung dan pola situs. | Bedakan usulan URL dari URL aktif. Hindari tahun kecuali periode itu inti topik. |
| Gambar | Pilih foto berizin, skema proses atau contoh produk yang menambah pemahaman. | Letakkan dekat penjelasan. Tulis alt berdasarkan visual aktual, hindari kata kunci tambahan. |

Jangan memakai batas karakter atau jumlah kata sebagai syarat peringkat. Bila klien punya batas eksplisit, hitung dan patuhi tanpa mengorbankan akurasi. Pilihan judul boleh menyorot kueri asli, hasil praktis, skenario, perbandingan dan konteks lokal. Pilih berdasarkan kejelasan, ketepatan, relevansi dan manfaat klik.

## Tautan, media dan data terstruktur

1. Buat peta **URL asal | paragraf atau H2 | jangkar | URL tujuan | manfaat | status**. Telusuri tautan internal ke tujuan akhir yang tepat bahasa dan topiknya. Sarankan tautan balik dari artikel induk bila bermanfaat. Gunakan tautan HTML yang dapat diikuti dan jangkar yang sudah bermakna saat dibaca terpisah. Hindari “klik di sini”, tumpukan tautan identik, URL tebakan dan tautan lingkaran tanpa manfaat.
2. Letakkan sumber primer pada kalimat relevan. Untuk tabel, nyatakan sumber, periode, ruang lingkup dan pengecualian di baris atau catatan dekat tabel. Tandai hubungan komersial secara tepat. Laman pesaing hanya sebagai referensi publik jika memang sumber pertama untuk fakta mereka sendiri.
3. Nyatakan tujuan, subjek, posisi, hak pakai, keterangan gambar dan usulan nama berkas. Jika belum melihat gambar, tulis arahan foto dan calon alt bersyarat. Gunakan alt kosong untuk dekorasi murni. Untuk grafik berikan juga data atau kesimpulan dalam teks. Cek dimensi, kompresi, tampilan responsif dan keterbacaan. Jangan menyebut gambar ilustrasi sebagai bukti lapangan.
4. Cocokkan data terstruktur dengan konten yang terlihat. Pertimbangkan Article atau BlogPosting untuk tulisan, BreadcrumbList untuk jalur navigasi yang ada, Organization atau LocalBusiness bila entitas dan data bisnis dapat dibuktikan. Service dapat menggambarkan layanan jika sesuai, tanpa menjanjikan fitur khusus. Bedakan entitas tingkat situs dan entitas halaman. Periksa keluaran CMS agar tidak menggandakan entitas atau menerbitkan alamat berbeda.
5. Jika diminta JSON-LD, isi hanya properti yang didukung data asli. Periksa tipe, @id, URL absolut, penulis, penerbit, gambar, headline, tanggal nyata dan zona waktu. Validasi sintaks, cocokkan nilai ke naskah, lalu gunakan validator yang sesuai bila tersedia. Jika syarat wajib belum ada, berikan rekomendasi dan daftar kekurangan. Jangan membuat ulasan, rating, kredensial, penulis atau tanggal pembaruan.
6. Pisahkan FAQ bagi pembaca dari dukungan hasil kaya. Google menghentikan hasil kaya FAQ pada 2026. Jangan otomatis menyisipkan FAQPage atau HowTo untuk menjanjikan tampilan khusus. Periksa [pembaruan resmi](https://developers.google.com/search/updates) sebelum memberi saran fitur yang bisa berubah. Jangan mensyaratkan file atau schema khusus untuk muncul di AI Search Google.

## Daftar periksa untuk tim web

- Bedakan **lulus**, **perlu perbaikan**, **belum diuji**, dan **tidak berlaku**. Tampilkan bukti atau alasan tiap status. Jangan menandai hal teknis sebagai lulus hanya dengan membaca naskah.
- Cek URL akhir dan respons yang sesuai. Telusuri 404, 5xx, pengalihan berantai dan halaman yang tampak kosong walau 200. Cek apakah pengunjung serta perayap dapat mengakses materi utama. Periksa robots.txt, meta robots, X-Robots-Tag, noindex, canonical dan pembatas cuplikan secara terpisah. Jangan mengubah pengaturan privasi atau membuka halaman terbatas.
- Untuk Google AI Search, tinjau status indeks, kemungkinan tampil dengan cuplikan dan pengaturan partisipasi yang tersedia di Search Console. Jangan menyimpulkan indeksasi dari kode 200 saja. Jika properti tidak dapat diperiksa, catat verifikasi tertunda.
- Pastikan salinan penting tersedia sebagai teks HTML yang tampil, termasuk jika situs memakai JavaScript. Periksa satu H1 editorial, hierarki heading, tabel di layar sempit, tautan, formulir, aksesibilitas, gambar, kecepatan dan stabilitas tata letak. Jangan mengirim formulir atau mengubah situs tanpa instruksi.
- Periksa apakah halaman mudah ditemukan dari navigasi dan tautan masuk. Sertakan URL canonical yang layak di sitemap bila sesuai. Jika migrasi disetujui, petakan lama ke baru, pilih pengalihan permanen yang sesuai, perbarui canonical, sitemap, hreflang serta tautan masuk, lalu cek ulang. Jangan mengganti URL hanya untuk menyisipkan kata kunci.
- Untuk dua bahasa, gunakan URL stabil terpisah, tautan pemilih bahasa dan pasangan hreflang dua arah termasuk diri sendiri. Pakai kode tepat seperti id, en atau en-AU sesuai audiens. Setiap terjemahan yang berbeda biasanya memiliki canonical sendiri. Jangan arahkan semua bahasa ke satu URL. Verifikasi versi tujuan sebelum memberi markup siap pasang.
- Untuk klaim penulis, pengalaman atau prosedur yang sensitif, serahkan ke penelaah yang benar-benar berwenang bila perlu. Rekam tanggung jawab dan tanggal bila diketahui. Jangan menulis “sudah terbit”, “terindeks” atau “lolos validator” tanpa hasil nyata.

## Mengukur 30, 60 dan 90 hari

Tetapkan URL, tanggal revisi, tujuan, kelompok kueri, periode pembanding sepadan dan indikator utama. Gunakan ekspor nyata. Bandingkan periode dengan negara, perangkat, properti, mesin dan tipe pencarian yang sama. Catat perubahan situs, kampanye dan musim yang bisa memengaruhi data.

| Waktu | Yang diperiksa | Keputusan |
|---|---|---|
| Awal | Status teknis, URL dan intent pemilik, klik, impresi, CTR, posisi rata-rata, rujukan dan tindakan yang dapat diukur | Simpan patokan awal serta versi naskah. Tandai data yang belum ada. |
| Hari 30 | Penemuan, pengindeksan, kueri awal dan halaman yang menerima impresi | Atasi masalah indeks, kecocokan kueri dan tautan sebelum menambah artikel. |
| Hari 60 | Klik dan CTR per kueri, halaman yang bersaing, konversi relevan, akurasi jawaban dan sumber | Teliti potongan hasil, judul, celah informasi dan tujuan CTA. |
| Hari 90 | Perubahan yang konsisten, kualitas kunjungan, hasil bisnis, sumber lokal, kutipan dan perubahan aturan | Pertahankan, perbarui, gabungkan atau perluas. Jelaskan dasar dan keterbatasannya. |

Hitung CTR agregat dari jumlah klik dibagi jumlah impresi jika penyebut positif. Bedakan selisih poin persentase dan perubahan relatif. Hindari perubahan persentase dari nol. Posisi rata-rata tidak setara peringkat tetap. Catat keterbatasan penyaringan kueri.

Pisahkan laporan fitur AI Google bila tersedia, kutipan Bing, rujukan di analitik situs, penyebutan merek dan sampel pertanyaan manual. Jangan menjumlahkan laporan yang tumpang tindih. Untuk uji manual, simpan pertanyaan, variasi, bahasa, tanggal, platform, wilayah, versi bila terlihat, tautan yang dirujuk dan apakah klaim sesuai sumber. Jangan menganggap sekali muncul mewakili semua pengguna. Catat “tidak dapat diukur” jika tidak ada akses. Hindari janji traffic atau sitasi.

## Rujukan teknis untuk diperiksa ulang

- [Konten bermanfaat dan tepercaya](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), [kebijakan spam](https://developers.google.com/search/docs/essentials/spam-policies), [pencarian generatif](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide), [atribusi dan pemeriksaan fakta](https://developers.google.com/search/docs/fundamentals/gen-ai-attribution-factuality).
- [Judul](https://developers.google.com/search/docs/appearance/title-link), [cuplikan](https://developers.google.com/search/docs/appearance/snippet), [tautan](https://developers.google.com/search/docs/crawling-indexing/links-crawlable), [gambar](https://developers.google.com/search/docs/appearance/google-images).
- [Data terstruktur](https://developers.google.com/search/docs/appearance/structured-data/sd-policies), [Article](https://developers.google.com/search/docs/appearance/structured-data/article), [canonical](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls), [versi lokal](https://developers.google.com/search/docs/specialty/international/localized-versions).
- [Kinerja di Search Console](https://support.google.com/webmasters/answer/7576553), [laporan fitur AI Google](https://developers.google.com/search/blog/2026/12/search-generative-ai-insights), [AI Performance Bing](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/).

Jangan menganggap daftar ini sebagai referensi materi artikel. Verifikasi penerapannya pada saat pekerjaan dilakukan.
