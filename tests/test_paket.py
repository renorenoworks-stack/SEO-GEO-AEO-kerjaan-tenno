"""Uji luring untuk isi panduan dan pemeriksa mekanis."""
import csv
import os
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
ROOT = Path(os.environ.get("ARTIKEL_SKILL_PATH", HERE)).resolve()
sys.path.insert(0, str(ROOT / "scripts"))
from periksa import check, cells


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def section(heading):
    """Baca satu bagian utama sampai H2 berikutnya."""
    text = read("SKILL.md")
    start = "\n## " + heading + "\n"
    if text.count(start) != 1:
        raise AssertionError(f"Perlu satu bagian {heading!r}")
    return text.split(start, 1)[1].split("\n## ", 1)[0]


def heading_ids(markdown):
    """ID heading unik untuk tautan internal yang digunakan dalam panduan."""
    headings = re.findall(r"^#{1,6} (.+)$", markdown, re.M)
    return [re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings]


class Paket(unittest.TestCase):
    def test_master(self):
        text = section("Master Prompt Lengkap")
        for pattern, n in [
            (r"^#### (\d+)\. ", 14),
            (r"^\| (\d+) \|", 20),
            (r"^(\d+)\. ", 31),
        ]:
            nums = list(map(int, re.findall(pattern, text, re.M)))
            self.assertEqual(nums, list(range(1, n + 1)))
        for phrase in ("35–70", "8/10", "Merge", "Refresh", "Hold", "Standalone",
                       "21. Naskah final", "31. Hasil 20 kriteria", "### Permintaan"):
            self.assertIn(phrase, text)

    def test_humanisasi(self):
        text = section("Panduan Humanisasi")
        for phrase in ("Bahasa Indonesia", "Contoh penyuntingan Indonesia",
                       "English dan lokalisasi", "Empat pembacaan akhir",
                       "Humanisasi", "Proofread", "Edit terbatas", "Audit", "Refresh"):
            self.assertIn(phrase, text)

    def test_kode_prompt(self):
        groups = {"R": 5, "I": 3, "C": 3, "O": 3, "W": 5, "E": 5,
                  "S": 3, "F": 3, "CL": 5}
        codes = [f"{k}{i}" for k, n in groups.items() for i in range(1, n + 1)]
        for heading, pattern, expected, width in [
            ("35 Perintah Khusus", r"^\| [A-Z]+\d+ \|", codes, 5),
            ("Buku dan artikel turunan", r"^\| \d+ \|", list(map(str, range(33))), 3),
        ]:
            rows = [cells(row) for row in section(heading).splitlines() if re.match(pattern, row)]
            self.assertEqual([row[0] for row in rows], expected)
            for row in rows:
                self.assertEqual(len(row), width)
                self.assertTrue(all(row), row)

    def test_rujukan_dan_tabel(self):
        for path in [ROOT / "SKILL.md", HERE / "README.md"]:
            text = path.read_text(encoding="utf-8")
            width = None
            for line in text.splitlines():
                if line.startswith("|"):
                    width = width or len(cells(line))
                    self.assertEqual(len(cells(line)), width, (path, line))
                else:
                    width = None
            for dest in re.findall(r"\]\(([^)]+)\)", text):
                if dest.startswith("https://"):
                    continue
                name, sep, fragment = dest.partition("#")
                target = (ROOT / name).resolve() if name else path.resolve()
                if name:
                    self.assertTrue(target.is_file() and ROOT in target.parents, (path, dest))
                if sep:
                    ids = heading_ids(target.read_text(encoding="utf-8"))
                    self.assertEqual(ids.count(fragment), 1, (path, dest))

    def test_pintu_masuk(self):
        skill = read("SKILL.md")
        self.assertTrue(skill.startswith("---\nname: artikel-seo-geo-aeo\n"))
        self.assertIn("$artikel-seo-geo-aeo", read("agents/openai.yaml"))
        self.assertNotIn("TODO", skill)
        self.assertNotRegex(skill, r"references/|assets/(?:brief\.md|sumber\.csv)")
        self.assertNotRegex(skill, r"\]\((?!https://|#)")
        menu = section("Cara memanggil")
        for command in [
            "MENU", "DAFTAR COMMAND", "MASTER PROMPT LENGKAP", "PANDUAN HUMANISASI",
            "35 PERINTAH KHUSUS", "DAFTAR SUMBER", "DAFTAR PROMPT", "TEMPLATE BRIEF",
            "ARTIKEL", "ARTIKEL SAJA", "LENGKAP", "RISET", "BRIEF", "AUDIT", "REFRESH",
            "HUMANISASI", "PROOFREAD", "EDIT TERBATAS", "BILINGUAL", "KALENDER",
            "ANTREAN", "JALANKAN ID", "FILE", "PROMPT",
        ]:
            self.assertIn(f"`{command}`", menu)
        self.assertIn("R4 → I1 → C2 → O1", menu)

    def test_daftar_sumber(self):
        data = section("Daftar Sumber")
        csv_blocks = re.findall(r"^```csv\n(.*?)\n```$", data, re.M | re.S)
        self.assertEqual(len(csv_blocks), 1)
        rows = list(csv.reader(csv_blocks[0].splitlines(), strict=True))
        self.assertEqual(rows[0], "proyek topik bahasa wilayah jenis penerbit url_publik ruang_lingkup tanggal_berlaku tanggal_cek status catatan_publik".split())
        for row in rows[1:]:
            self.assertEqual(len(row), len(rows[0]))
            self.assertIn(row[10], ("aktif", "tinjau", "arsip"))
            self.assertTrue(row[6].startswith("https://"))
        editorial = data.split("### Rujukan editorial\n", 1)[1]
        urls = re.findall(r"\]\((https://[^)]+)\)", editorial)
        self.assertGreaterEqual(len(set(urls)), 19)
        self.assertEqual(len(urls), len(set(urls)))


class Artikel(unittest.TestCase):
    def test_indonesia(self):
        text = ("# Cara Membandingkan Harga Cetak\n\n"
                "Sebelum membandingkan harga cetak buku, kirim spesifikasi yang sama ke setiap percetakan. "
                "Cantumkan ukuran jadi, jumlah halaman, jenis kertas, warna isi, jilid, dan jumlah eksemplar. "
                "Lalu periksa apakah biaya kirim dan cetak contoh sudah masuk dalam penawaran.\n\n"
                "## Periksa biaya kirim\n\nTanyakan biaya sampai ke alamat Anda.")
        result = check(text)
        self.assertFalse(result["errors"])
        self.assertFalse(result["notes"])
        self.assertEqual(result["opening"], len(text.split("\n\n")[1].split()))

    def test_lindungi_bagian_inggris(self):
        phrase = "up to 5 working days"
        text = "# Delivery\n\nYour order may take up to 5 working days."
        self.assertFalse(check(text, [phrase])["errors"])
        self.assertTrue(check(text.replace("5", "3"), [phrase])["errors"])

    def test_judul(self):
        for bad in ("Isi", "# Satu\n\n# Dua\n\nIsi", "# H1\n### H3\nIsi", "# Kosong"):
            self.assertTrue(check(bad)["errors"])

    def test_penanda_dan_link(self):
        for bad in ("[INTERNAL LINK: Kontak]", "[BUSINESS CONFIRMATION REQUIRED]",
                    "[Kontak]()", "[Cek](#)", "[](https://example.org)", "{{nama}}"):
            self.assertTrue(check("# Judul\n\n" + bad)["errors"])
        self.assertFalse(check("# H1\n\nBaca [Panduan](https://example.org).")["errors"])

    def test_tabel(self):
        header = "# Panduan\n\nPilih ukuran.\n\n| Ukuran | Isi |\n|---|---|\n"
        self.assertTrue(check(header + "| L | X | Y |")["errors"])
        self.assertFalse(check(header + r"| L | X \| Y |")["errors"])
        self.assertTrue(check(header.replace("|---|---|", "|---|---|---|") + "| A | B |")["errors"])

    def test_peringatan_bukan_syarat_mutlak(self):
        report = check("# Sample\n\nLook no further for advice.")
        self.assertFalse(report["errors"])
        self.assertGreaterEqual(len(report["notes"]), 2)

    def test_blok_kode(self):
        self.assertFalse(check("# A\n\nContoh.\n\n~~~\n# Contoh\n[TODO]\n~~~")["errors"])

    def test_cli(self):
        with tempfile.TemporaryDirectory() as tmp:
            sample = Path(tmp) / "contoh.md"
            lock = Path(tmp) / "kunci.txt"
            args = [sys.executable, str(ROOT / "scripts/periksa.py"), str(sample), "--kunci", str(lock)]
            def run():
                return subprocess.run(args, capture_output=True, check=False).returncode
            self.assertEqual(run(), 2)
            lock.write_text("Kata tetap", encoding="utf-8")
            sample.write_text("# Uji\n\nKata tetap.", encoding="utf-8")
            self.assertEqual(run(), 0)
            sample.write_text("# Uji\n\nBerubah.", encoding="utf-8")
            self.assertEqual(run(), 1)


if __name__ == "__main__":
    unittest.main()
