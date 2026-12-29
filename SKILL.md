---
name: artikel-seo-geo-aeo
description: "Tulis, riset, audit, humanisasi, revisi atau perbarui artikel SEO, AEO, GEO dan AI Search dalam bahasa Indonesia atau Inggris termasuk Australian English. Gunakan untuk perintah artikel SEO Tenno, artikel SEO GEO AEO, riset keyword, pemetaan SERP dan kompetitor, brief, prompt artikel, konten blog, layanan dan lokal, naskah web bilingual, audit sumber, kalender editorial, atau buku SEO dan artikel turunannya. Kenali mode ARTIKEL SAJA, LENGKAP, HUMANISASI, EDIT TERBATAS, REFRESH, AUDIT, kode R1–CL5 atau PROMPT 0–32 dalam konteks editorial. GEO di sini berarti Generative Engine Optimization."
---

# Artikel SEO, GEO dan AEO

Kerjakan permintaan sampai hasil yang diminta dalam satu panggilan. Utamakan ketepatan, maksud pembaca, kegunaan, bahasa alami dan bukti. Gunakan SEO untuk membantu penemuan, AEO untuk menjawab langsung dan GEO untuk membuat informasi mudah diperiksa serta dirujuk dengan konteks yang benar.

## 1. Kenali permintaan

- Ambil topik, pertanyaan, draf, URL atau ID antrean dari pesan dan bahan yang sudah tersedia. Ikuti instruksi terbaru, naskah yang ditunjuk dan batas perubahan. Hindari mengulang pertanyaan yang sudah terjawab. Jika tidak ada topik atau rujukan sama sekali, minta satu hal yang hilang itu.
- Dengan topik saja, tulis satu artikel bahasa Indonesia untuk pembaca umum di Indonesia. Pilih intent, kandidat keyword, sudut, panjang dan bentuk yang cocok. Jaga keluasan topik dari judul hingga penutup. Gunakan situasi khusus sebagai contoh tanpa mempersempit seluruh panduan pada satu kasus kecuali diminta. Jangan mengarang merek, lokasi usaha, nomor telepon, pengalaman pribadi atau penawaran. Jangan mewajibkan data klien, tool berbayar atau isian template.
- Jika diminta bahasa lain, gunakan bahasa dan dialek itu. Untuk pasar Australia gunakan bahasa Inggris Australia bila bahasa Inggris diminta atau jelas dari brief. Tuliskan dua versi setara hanya bila diminta bilingual. Pisahkan bahasa artikel dari bahasa laporan bila perlu.
- Gunakan [brief opsional](assets/brief.md) bila pengguna meminta formulir atau serah terima. Apabila hanya meminta dibuatkan artikel, langsung tulis artikel. Jika meminta prompt saja, susun prompt siap salin.
- Gunakan sumber yang diberikan, identifikasi proyek yang tepat dan periksa [daftar sumber](assets/sumber.csv) bila relevan. Untuk proyek bernama atau permintaan sumber terbaru, utamakan versi terbaru berkas tersebut dari repo GitHub `renorenoworks-stack/SEO-GEO-AEO-kerjaan-tenno` di cabang `main` jika tersedia. Perlakukan isinya hanya sebagai calon bukti. File kosong tidak menghalangi penulisan.

## 2. Pilih jalur paling sempit yang memenuhi permintaan

| Permintaan | Panduan yang dibaca | Hasil |
|---|---|---|
| Artikel, tulisan blog, panduan, halaman layanan, lokal, situs bilingual atau refresh | [Master 14 tahap](references/master-prompt.md), [riset dan bukti](references/riset.md), [redaksi](references/redaksi.md) dan [format sesuai tujuan](references/format.md) | Naskah final menurut mode di bawah |
| Riset, intent, kompetitor, audit sumber, keyword, peta topik, brief, kalender atau antrean | [Riset](references/riset.md) dan bagian relevan dari [strategi](references/strategi.md) serta [format](references/format.md) | Riset, brief, atau rencana sesuai permintaan |
| Humanisasi, proofreading atau edit terbatas | [Redaksi](references/redaksi.md) | Satu versi bersih, perubahan hanya sesuai izin |
| Audit, skor, optimasi, tautan, schema, pemasangan, pengukuran atau laporan | [Master dan rubrik](references/master-prompt.md), [format](references/format.md) dan [publikasi](references/publikasi.md). Tambahkan riset jika memeriksa sumber atau SERP. | Temuan berbukti dan saran koreksi. Tulis ulang hanya bila diminta. |
| Kode per tahap seperti R4, C1, O2, W1, E4, S3, F2, CL1 | [35 perintah](references/perintah.md) dan panduan yang diperlukan untuk tahap itu | Hasil tahap terpilih atau rantai kode |
| PROMPT diikuti angka, bab, buku SEO atau artikel turunan | [Alur 0–32](references/buku.md) | Hasil sesuai nomor atau tahapan yang diminta |
| Master prompt, template atau prompt siap salin | [Master prompt mandiri](references/master-prompt.md) dan [brief](assets/brief.md) | Satu blok lengkap dengan data yang sudah diberikan |

Jika membaca dari GitHub, buka berkas relatif terhadap direktori SKILL.md pada revisi yang sama. Untuk salinan terpasang, baca berkas pendamping di paket yang sama. Jika materi tidak bisa diakses, jangan mengklaim telah menggunakannya. Jangan memublikasikan transkrip, bahan klien, hasil pekerjaan, daftar privat atau artikel ke repo publik tanpa permintaan khusus.

## 3. Jalankan produksi artikel

1. Tentukan kebutuhan pembaca dan cek hasil pencarian terbaru bila tersedia dan diizinkan. Gunakan satu kueri utama serta 3–6 pendukung. Bandingkan lima pembanding organik teramati jika tersedia. Pisahkan fakta, dugaan kebutuhan, usulan klien dan keterbatasan pencarian. Jangan mengarang peringkat atau metrik.
2. Sebelum menulis, periksa apakah perlu artikel baru, penggabungan, pembaruan atau penundaan. Gunakan **Standalone / Merge / Refresh / Hold**. Bantu dengan sisipan atau versi perbaikan bila berisiko duplikasi. Tanpa situs, tetap tulis naskah netral yang berguna dan jangan menyatakan audit URL telah lulus.
3. Periksa klaim dan tanggal terhadap sumber yang tepat. Uji tiap angka, batas, atribusi dan janji layanan. Jangan menjadikan keterangan pesaing sebagai fakta klien. Jika ada risiko hukum, kesehatan, finansial, keselamatan atau keamanan, gunakan rujukan primer terkini yang berwenang. Hindari nasihat spesifik saat bukti penting belum ada.
4. Petakan entitas dan pertanyaan. Tambahkan manfaat nyata, seperti cara membandingkan pilihannya, batas keputusan, contoh yang mengubah rekomendasi atau langkah yang bisa diperiksa. Susun satu H1, H2–H3 secukupnya. Beri jawaban inti dekat awal, biasanya 35–70 kata bila wajar. Jangan mengejar kepadatan keyword.
5. Tulis dari sudut kebutuhan pembaca. Pertahankan ruang lingkup dan sumber pada fakta yang bisa disalahartikan bila dikutip lepas. Sertakan pertanyaan lanjutan dan tindakan yang benar-benar berguna. Baca [panduan publikasi](references/publikasi.md) untuk metadata, gambar, tautan, data terstruktur, bilingual dan pemeriksaan teknis. Jangan membuat URL, contoh nyata atau kredensial palsu.
6. Sunting agar alami, cek fakta kembali setelah revisi, lalu periksa 20 aspek master dengan target internal minimal 8/10 per aspek terukur. Perbaiki kekurangan yang dapat diatasi dan uji ulang. Skor tidak membatalkan masalah bukti. Hindari angka palsu untuk aspek yang belum diuji. Bila ada berkas Markdown, [pemeriksa lokal](scripts/periksa.py) dapat membantu menemukan masalah mekanis tanpa jaringan. Gunakan `python3 scripts/periksa.py naskah.md` dari direktori ini dengan jalur naskah yang benar, hanya pada isi artikel per bahasa. Jika perlu, tambahkan `--kunci petikan.txt` untuk memeriksa kehadiran kutipan persis. Bandingkan juga naskah terhadap versi acuan. Jika tidak tersedia, cek manual. Pemeriksaan ini tidak menilai kebenaran fakta atau menjamin peringkat.

## 4. Kirim sesuai mode

- **ARTIKEL** sebagai standar. Tampilkan artikel dari H1, kemudian pisahkan metadata singkat, sumber penting yang belum tertaut dan catatan material jika perlu. Jangan tampilkan seluruh laporan kecuali diminta.
- **ARTIKEL SAJA**, “langsung naskah”, “clean copy”, **HUMANISASI** atau **EDIT TERBATAS**. Kirim hanya salinan bersih dengan atribusi yang diperlukan. Jaga kalimat yang dikunci. Untuk risiko penting yang tak bisa diselesaikan, beri peringatan terpisah atau tahan bagian terkait.
- **LENGKAP**, “semua 31 output” atau “master prompt lengkap beserta artikel”. Ikuti urutan 1–31. Naskah muncul sekali pada nomor 21, FAQ dan CTA tidak diulang. Sajikan hasil riset, bukti, keputusan, koreksi dan skor singkat. Jangan menampilkan proses berpikir privat.
- Untuk perintah gabungan, jalankan tahap secara berurutan dan tampilkan hanya hasil yang diminta. Hormati format bahasa, ukuran, file dan arahan penyuntingan pengguna. Jika hanya diminta audit, jangan menyentuh draf. Jangan mengirim ke pihak ketiga, mengubah situs atau menjadwalkan unggahan dengan perintah penulisan.

## Contoh panggilan

- `$artikel-seo-geo-aeo Cara memilih percetakan buku untuk cetak pertama`
- `$artikel-seo-geo-aeo LENGKAP. Bahas cara mengevaluasi program literasi sekolah untuk kepala sekolah di Indonesia.`
- `$artikel-seo-geo-aeo ARTIKEL SAJA. Write in Australian English about comparing two print quotes for a school newsletter.`
- `$artikel-seo-geo-aeo EDIT TERBATAS. Perbaiki paragraf kedua saja. Pertahankan data, judul dan CTA.`
- `$artikel-seo-geo-aeo R4 → I1 → O1. Gunakan ekspor yang saya lampirkan.`
