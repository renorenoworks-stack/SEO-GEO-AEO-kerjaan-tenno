"""Cek mekanis satu artikel Markdown UTF-8 tanpa jaringan dan tanpa menulis berkas."""
import argparse
import re
import sys
from pathlib import Path

HEADING = re.compile(r"^ {0,3}(#{1,6})[ \t]+(.+?)\s*$")
PLACEHOLDER = re.compile(
    r"\[(?:(?:BUSINESS |SOURCE )?CONFIRMATION REQUIRED|INTERNAL LINK:[^]]*|"
    r"SUMBER DIPERLUKAN|ISI [^]]+|NAMA BRAND|TOPIK|URL|KEYWORD UTAMA|TBD|TODO)\](?!\()"
    r"|\{\{[^}]+\}\}|<PRIVATE_[A-Z_]+>", re.I
)
GENERIC = re.compile(
    r"\b(di era digital (?:ini|yang)|perlu diketahui bahwa|solusi terbaik|"
    r"look no further|in today['’]s fast-paced world|your trusted partner|"
    r"when it comes to|best-in-class|we['’]ve got you covered)\b", re.I
)
LINK = re.compile(r"(!?)\[([^\]\n]*)\]\(([^)\n]*)\)")
ANCHOR = re.compile(r"(?:klik di sini|di sini|selengkapnya|click here|read more)", re.I)


def visible_lines(markdown):
    """Lewati blok kode agar contoh sintaks tidak dihitung sebagai isi artikel."""
    fence = ""
    for number, raw in enumerate(markdown.lstrip("\ufeff").splitlines(), 1):
        line = raw.rstrip()
        match = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if fence:
            if re.fullmatch(r" {0,3}" + re.escape(fence[0]) + "{%d,}" % len(fence), line):
                fence = ""
            continue
        if match:
            fence = match[1]
            continue
        yield number, line


def cells(line):
    row = line.strip()
    if row.startswith("|"):
        row = row[1:]
    if row.endswith("|") and not row.endswith(r"\|"):
        row = row[:-1]
    return [cell.strip() for cell in re.split(r"(?<!\\)\|", row)]


def check(markdown, locked=()):
    lines = list(visible_lines(markdown))
    errors, notes = [], []
    titles, level, words = 0, 0, 0
    first_para, collecting = [], False
    seen, previous = {}, ""
    table_width = 0
    for index, (n, line) in enumerate(lines):
        plain = line.strip()
        if not plain:
            if first_para:
                collecting = False
            table_width = 0
            continue
        if PLACEHOLDER.search(line):
            errors.append(f"L{n} Penanda kerja masih terlihat.")
        if GENERIC.search(line):
            notes.append(f"L{n} Tinjau ungkapan yang terlalu umum.")
        for image, anchor, target in LINK.findall(line):
            target = target.strip()
            if target in ("", "#") or re.match(r"(?:javascript|data):", target, re.I):
                errors.append(f"L{n} Tujuan tautan kosong atau tidak layak.")
            if not image and not anchor.strip():
                errors.append(f"L{n} Tautan tanpa teks jangkar.")
            if not image and ANCHOR.fullmatch(anchor.strip()):
                notes.append(f"L{n} Buat jangkar lebih deskriptif.")
            if image and not anchor.strip():
                notes.append(f"L{n} Pastikan gambar dengan alt kosong memang dekoratif.")

        heading = HEADING.match(line)
        if heading:
            new_level = len(heading[1])
            if new_level == 1:
                titles += 1
            elif new_level > level + 1:
                errors.append(f"L{n} Hierarki heading melompat ke H{new_level}.")
            if new_level > 3:
                notes.append(f"L{n} Tinjau kedalaman struktur.")
            key = heading[2].casefold().strip()
            if key in seen:
                notes.append(f"L{n} Heading sama dengan L{seen[key]}.")
            seen[key] = n
            level = new_level
            collecting = new_level == 1 and titles == 1
            table_width = 0
            continue

        row = cells(line)
        if len(row) > 1 and all(re.fullmatch(r":?-{3,}:?", c) for c in row):
            table_width = len(row)
            if index == 0 or len(cells(lines[index - 1][1])) != table_width:
                errors.append(f"L{n} Jumlah kolom pemisah dan header tabel berbeda.")
            collecting = False
            continue
        if table_width:
            if len(row) == 1:
                table_width = 0
            elif len(row) != table_width:
                errors.append(f"L{n} Tabel berisi {len(row)} kolom, perlu {table_width}.")
        if re.fullmatch(r"(?:-+|_+|\*+)", plain):
            continue
        body = LINK.sub(r"\2", line)
        tokens = re.findall(r"\w+(?:[-’']\w+)*", body, re.UNICODE)
        words += len(tokens)
        if collecting:
            first_para.extend(tokens)
        key = " ".join(plain.casefold().split())
        if len(key) >= 35 and key == previous:
            notes.append(f"L{n} Baris sama persis dengan isi sebelumnya.")
        previous = key
    if titles != 1:
        errors.append(f"Ditemukan {titles} H1. Periksa satu naskah per bahasa.")
    if words == 0:
        errors.append("Tidak ditemukan isi artikel.")
    if titles and not 35 <= len(first_para) <= 70:
        notes.append("Tinjau jawaban pembuka. Rentang 35–70 kata bersifat editorial.")
    for number, text in enumerate(locked, 1):
        if not text.strip() or text not in markdown:
            errors.append(f"Bagian terkunci ke-{number} hilang atau berubah.")
    return {"words": words, "opening": len(first_para), "errors": errors, "notes": notes}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("artikel", type=Path, help="Naskah saja, H1 Markdown (#), tanpa metadata.")
    parser.add_argument("--kunci", type=Path, action="append", default=[],
                        help="Berkas berisi satu petikan yang harus tetap sama, dapat diulang.")
    args = parser.parse_args()
    try:
        report = check(args.artikel.read_text(encoding="utf-8-sig"),
                       [p.read_text(encoding="utf-8-sig").rstrip("\n") for p in args.kunci])
    except (OSError, UnicodeError) as error:
        print(f"Tidak dapat membaca berkas. {error}", file=sys.stderr)
        return 2
    print(f"Perkiraan kata isi tanpa heading {report['words']}, pembuka {report['opening']}.")
    for message in report["errors"]:
        print("PERBAIKI", message)
    for message in report["notes"]:
        print("TINJAU", message)
    print("Pemeriksaan pola saja. Verifikasi fakta, kesetiaan makna dan tujuan URL tetap diperlukan.")
    return 1 if report["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
