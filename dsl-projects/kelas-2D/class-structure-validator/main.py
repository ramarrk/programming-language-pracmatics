import re
import sys
from lark import Lark
from lark.exceptions import UnexpectedEOF, UnexpectedInput

PASCAL = re.compile(r"^[A-Z][A-Za-z0-9]*$")
CAMEL = re.compile(r"^[a-z][A-Za-z0-9]*$")

NAMA_TOKEN = {
    "SEMICOLON": "';'",
    "LPAR": "'('",
    "RPAR": "')'",
    "LBRACE": "'{'",
    "RBRACE": "'}'",
    "COMMA": "','",
    "CLASS": "kata kunci 'class'",
    "MODIFIER": "modifier (public, private, atau protected)",
    "IDENT": "nama (identifier)",
    "$END": "akhir file",
}

PETUNJUK = {
    "SEMICOLON": "Periksa apakah deklarasi atribut sudah diakhiri dengan ';'.",
    "RPAR": "Periksa apakah tanda kurung ')' sudah ditutup.",
    "RBRACE": "Periksa apakah tanda kurung kurawal '}' sudah ditutup.",
}


def muat_parser():
    with open("grammar.lark", encoding="utf-8") as f:
        return Lark(
            f.read(),
            parser="earley",
            propagate_positions=True,
            maybe_placeholders=True,
        )


def format_diharapkan(token_diharapkan):
    nama = sorted({NAMA_TOKEN.get(t, t) for t in token_diharapkan})
    return " atau ".join(nama)


def cari_petunjuk(token_diharapkan):
    for t in ("SEMICOLON", "RPAR", "RBRACE"):
        if t in token_diharapkan:
            return PETUNJUK[t]
    return None


def laporkan_error(e, kode):
    if isinstance(e, UnexpectedEOF):
        diharapkan = list(e.expected)
        print("SYNTAX ERROR: file berakhir sebelum class selesai.")
        print(f"Diharapkan: {format_diharapkan(diharapkan)}")
        petunjuk = cari_petunjuk(diharapkan)
        if petunjuk:
            print(f"Petunjuk  : {petunjuk}")
        return

    baris = kode.splitlines()
    teks = baris[e.line - 1] if 0 < e.line <= len(baris) else ""
    nomor = f"{e.line} | "
    diharapkan = list(getattr(e, "allowed", None) or [])

    print(f"SYNTAX ERROR di baris {e.line}, kolom {e.column}")
    print(f"  {nomor}{teks}")
    print(f"  {' ' * (len(nomor) + e.column - 1)}^")
    print(f"Ditemukan : '{getattr(e, 'char', '')}'")
    if diharapkan:
        print(f"Diharapkan: {format_diharapkan(diharapkan)}")
        petunjuk = cari_petunjuk(diharapkan)
        if petunjuk:
            print(f"Petunjuk  : {petunjuk}")


def format_param(params):
    if params is None:
        return ""
    return ", ".join(f"{p.children[0]} {p.children[1]}" for p in params.children)


def tampilkan_struktur(tree):
    kelas = tree.children[0]
    atribut, konstruktor, metode = [], [], []

    for m in tree.children[1:]:
        if m.data == "attribute":
            mod, tipe, nama = m.children
            awalan = f"{mod} " if mod else ""
            atribut.append(f"  [Baris {nama.line}] {awalan}{tipe} {nama}")
        elif m.data == "constructor":
            mod, nama, params = m.children
            awalan = f"{mod} " if mod else ""
            konstruktor.append(f"  [Baris {nama.line}] {awalan}{nama}({format_param(params)})")
        else:
            mod, tipe, nama, params = m.children
            awalan = f"{mod} " if mod else ""
            metode.append(f"  [Baris {nama.line}] {awalan}{tipe} {nama}({format_param(params)})")

    print("PARSE OK: sintaks sesuai grammar.")
    print(f"Class       : {kelas} (baris {kelas.line})")
    for judul, daftar in (("Atribut", atribut), ("Constructor", konstruktor), ("Method", metode)):
        print(f"{judul:<12}: {len(daftar)}")
        for baris_teks in daftar:
            print(baris_teks)

def validasi_class_atribut(tree):
    errors = []
    kelas = tree.children[0]
    if not PASCAL.match(str(kelas)):
        errors.append((kelas.line, f"R1: Nama class '{kelas}' harus PascalCase."))

    sudah_ada = {}
    for m in tree.children[1:]:
        if m.data != "attribute":
            continue
        mod, tipe, nama = m.children

        if not CAMEL.match(str(nama)):
            errors.append((nama.line, f"R2: Nama atribut '{nama}' harus camelCase."))

        if mod is None or str(mod) != "private":
            errors.append((nama.line, f"R3: Atribut '{nama}' harus private."))

        if str(nama) in sudah_ada:
            errors.append((nama.line, f"R4: Atribut '{nama}' sudah dideklarasikan di baris {sudah_ada[str(nama)]}."))
        else:
            sudah_ada[str(nama)] = nama.line

        if str(tipe) == "void":
            errors.append((nama.line, f"R5: Tipe atribut '{nama}' tidak boleh void."))

    errors.sort(key=lambda e: e[0])
    return errors

def main():
    if len(sys.argv) != 2:
        print("Cara pakai: python main.py <file_dsl>")
        return

    parser = muat_parser()
    with open(sys.argv[1], encoding="utf-8") as f:
        kode = f.read()

    try:
        tree = parser.parse(kode)
    except UnexpectedInput as e:
        laporkan_error(e, kode)
        return

    tampilkan_struktur(tree)

    print()
    print("Hasil validasi rule R1 sampai R5:")
    errors = validasi_class_atribut(tree)
    if not errors:
        print("  Semua rule terpenuhi.")
    else:
        for baris, pesan in errors:
            print(f"  [Baris {baris}] {pesan}")
        print(f"  INVALID: {len(errors)} pelanggaran.")


main()