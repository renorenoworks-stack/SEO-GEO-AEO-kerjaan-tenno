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


class Paket(unittest.TestCase):
    def test_master(self):
        text = read("references/master-prompt.md")
        for pattern, first, last in [
            (r"^### (\d+)\. ", 1, 14),
            (r"^\| (\d+) \|", 1, 20),
            (r"^(\d+)\. ", 1, 31),
        ]:
            nums = list(map(int, re.findall(pattern, text, re.M)))
            self.assertEqual(nums, list(range(first, last + 1)))
        for phrase in ("35–70", "8/10", "Merge", "Refresh", "Hold", "Standalone"):
            self.assertIn(phrase, text)

    def test_kode_prompt(self):
        text = read("references/perintah.md")
        groups = {"R": 5, "I": 3, "C": 3, "O": 3, "W": 5, "E": 5,
                  "S": 3, "F": 3, "CL": 5}
        codes = [f"{k}{i}" for k, n in groups.items() for i in range(1, n + 1)]
        self.assertEqual(re.findall(r"^\| ([A-Z]+\d+) \|", text, re.M), codes)
        book = read("references/buku.md")
        self.assertEqual(list(map(int, re.findall(r"^\| (\d+) \|", book, re.M))),
                         list(range(33)))

    def test_rujukan_dan_tabel(self):
        paths = [ROOT / "SKILL.md", HERE / "README.md"]
        paths += list((ROOT / "references").glob("*.md")) + list((ROOT / "assets").glob("*.md"))
        for path in paths:
            text = path.read_text(encoding="utf-8")
            width = None
            for line in text.splitlines():
                if line.startswith("|"):
                    width = width or len(cells(line))
                    self.assertEqual(len(cells(line)), width, (path, line))
                else:
                    width = None
            for dest in re.findall(r"\]\(([^)]+)\)", text):
                if dest.startswith(("https://", "#")):
                    continue
                base = ROOT if path.name == "README.md" else path.parent
                target = (base / dest.split("#")[0]).resolve()
                self.assertTrue(target.is_file() and ROOT in target.parents, (path, dest))

    def test_pintu_masuk(self):
        skill = read("SKILL.md")
        self.assertTrue(skill.startswith("---\nname: artikel-seo-geo-aeo\n"))
        self.assertIn("$artikel-seo-geo-aeo", read("agents/openai.yaml"))
        for path in (ROOT / "references").glob("*.md"):
            self.assertIn("references/" + path.name, skill)
        self.assertNotIn("TODO", skill)

    def test_daftar_sumber(self):
        rows = list(csv.reader(read("assets/sumber.csv").splitlines()))
        self.assertEqual(rows[0], "proyek topik bahasa wilayah jenis penerbit url_publik ruang_lingkup tanggal_berlaku tanggal_cek status catatan_publik".split())
        for row in rows[1:]:
            self.assertEqual(len(row), len(rows[0]))
            self.assertIn(row[10], ("aktif", "tinjau", "arsip"))
            self.assertTrue(row[6].startswith("https://"))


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
