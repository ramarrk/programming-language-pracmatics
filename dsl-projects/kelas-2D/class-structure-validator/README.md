# Class Structure Validator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![Lark](https://img.shields.io/badge/Parser-Lark%20(Earley)-green)
![Status](https://img.shields.io/badge/Status-Dalam%20Pengembangan-orange)

Domain-Specific Language (DSL) untuk memvalidasi struktur class, atribut, constructor, dan method. Pengguna menulis deklarasi class dengan sintaks yang menyerupai Java, lalu program memeriksa kesesuaiannya terhadap sekumpulan rule yang bersumber dari standar acuan dan melaporkan pelanggaran beserta nomor barisnya.

Proyek ini disusun sebagai tugas Evaluasi Akhir Semester (EAS) mata kuliah Programming Language Pragmatics Praktik, Program Studi Sarjana Terapan Teknik Informatika, Politeknik Negeri Bandung, tahun 2026.

---

## Informasi Kelompok

| Keterangan | Isi |
|---|---|
| Kelas | 2D-D4 |
| Mata kuliah | Programming Language Pragmatics Praktik |
| Program studi | Sarjana Terapan Teknik Informatika, Politeknik Negeri Bandung |

| No | Nama | NIM |
|---|---|---|
| 1 | Julfi Al Fikri Abdillah | 251524107 |
| 2 | M. Ramadhan Kurniawan | 251524111 |

---

## Daftar Isi

1. [Gambaran Umum](#1-gambaran-umum)
2. [Fitur](#2-fitur)
3. [Standar Acuan](#3-standar-acuan)
4. [Daftar Rule](#4-daftar-rule)
5. [Cara Kerja](#5-cara-kerja)
6. [Prasyarat dan Instalasi](#6-prasyarat-dan-instalasi)
7. [Cara Penggunaan](#7-cara-penggunaan)
8. [Contoh Masukan dan Keluaran](#8-contoh-masukan-dan-keluaran)
9. [Sintaks DSL](#9-sintaks-dsl)
10. [Struktur Folder](#10-struktur-folder)
11. [Pengujian](#11-pengujian)
12. [Status Pengembangan](#12-status-pengembangan)
13. [Batasan](#13-batasan)
14. [Referensi](#14-referensi)

---

## 1. Gambaran Umum

### 1.1 Latar Belakang

Kesalahan pada struktur class sering baru diketahui saat proses kompilasi. Contohnya constructor yang namanya berbeda dari nama class, atribut yang dideklarasikan dua kali, dua method dengan signature yang sama, dan parameter dengan nama yang sama dalam satu daftar parameter. Selain aturan yang diperiksa compiler, terdapat konvensi penulisan yang menjadi standar kualitas kode, misalnya penamaan PascalCase untuk class dan camelCase untuk atribut serta method.

### 1.2 Tujuan

1. Memvalidasi struktur class, atribut, constructor, dan method.
2. Memastikan penamaan mengikuti konvensi yang ditetapkan oleh standar acuan.
3. Mendeteksi deklarasi ganda pada atribut, constructor, method, dan parameter.
4. Menampilkan lokasi dan penjelasan setiap pelanggaran agar mudah diperbaiki.

Uraian lengkap tentang latar belakang, ruang lingkup, grammar, dan rule tersedia pada dokumen [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

---

## 2. Fitur

| Fitur | Keterangan |
|---|---|
| Pemeriksaan sintaks | Teks DSL dicocokkan dengan grammar. Jika tidak sesuai, program menampilkan baris, kolom, isi baris, penunjuk posisi, token yang ditemukan, token yang diharapkan, dan petunjuk perbaikan. |
| Ringkasan struktur | Jika sintaks sesuai, program menampilkan nama class, atribut, constructor, dan method beserta nomor barisnya. |
| Validasi rule | Struktur yang berhasil dibaca diperiksa terhadap rule R1 sampai R10 (lihat [Status Pengembangan](#12-status-pengembangan) untuk rule yang sudah aktif). |
| Pelaporan terurut | Setiap pelanggaran dilaporkan dengan format `[Baris N] Rx: pesan` dan diurutkan berdasarkan nomor baris. |
| Pemisahan tahap | Pemeriksaan sintaks (parsing) dan pemeriksaan rule (semantic analysis) berjalan sebagai dua tahap yang terpisah. |

---

## 3. Standar Acuan

Rule pada DSL ini bersumber dari tiga acuan.

| Acuan | Peran | Bagian yang Dipakai |
|---|---|---|
| Java Language Specification (JLS) SE 21, Bab 8 | Menentukan struktur class yang sah dan ketentuan compile-time error | 8.3, 8.4, 8.4.1, 8.4.2, 8.8, 8.8.2 |
| Google Java Style Guide | Menentukan konvensi penamaan | 5.2.2, 5.2.3, 5.2.5 |
| Prinsip encapsulation | Menentukan perlindungan data atribut | Atribut bersifat private |

Tautan sumber:

- JLS SE 21 Bab 8: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html
- Google Java Style Guide: https://google.github.io/styleguide/javaguide.html

Alasan pemilihan acuan dan keterkaitannya dengan setiap rule dijelaskan pada [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

---

## 4. Daftar Rule

| Rule | Isi | Objek | Acuan |
|---|---|---|---|
| R1 | Nama class harus PascalCase | Class | Google Java Style 5.2.2 |
| R2 | Nama atribut harus camelCase | Atribut | Google Java Style 5.2.5 |
| R3 | Atribut harus private | Atribut | Prinsip encapsulation |
| R4 | Atribut tidak boleh duplikat | Atribut | JLS 8.3 |
| R5 | Tipe atribut tidak boleh void | Atribut | JLS 8.3 |
| R6 | Nama constructor harus sama dengan nama class | Constructor | JLS 8.8 |
| R7 | Constructor tidak boleh memiliki signature yang sama | Constructor | JLS 8.8.2 dan 8.4.2 |
| R8 | Nama method harus camelCase | Method | Google Java Style 5.2.3 |
| R9 | Method tidak boleh memiliki signature yang sama | Method | JLS 8.4 dan 8.4.2 |
| R10 | Nama parameter tidak boleh duplikat dalam satu daftar parameter | Parameter | JLS 8.4.1 |

Catatan tentang signature: signature constructor ditentukan oleh urutan tipe parameter, sedangkan signature method ditentukan oleh nama method dan urutan tipe parameter. Nama parameter dan tipe kembalian tidak termasuk dalam signature.

---

## 5. Cara Kerja

Program bekerja dalam dua tahap.

```mermaid
flowchart LR
    A[File .dsl] --> B[Tahap 1: Parsing<br/>grammar.lark]
    B -->|Sintaks salah| C[Laporan error sintaks<br/>baris, kolom, petunjuk]
    B -->|Sintaks sesuai| D[Pohon parse]
    D --> E[Ringkasan struktur]
    D --> F[Tahap 2: Semantic Analysis<br/>rule R1 sampai R10]
    F --> G[Laporan pelanggaran rule<br/>atau semua rule terpenuhi]
```

1. **Parsing.** Pustaka Lark membaca `grammar.lark` dan mencocokkan isi file DSL dengan grammar tersebut. Apabila tidak cocok, program menghentikan proses dan menampilkan laporan error sintaks.
2. **Semantic analysis.** Apabila parsing berhasil, program menelusuri pohon parse untuk memeriksa rule. Hasil pemeriksaan ditampilkan sebagai daftar pelanggaran atau pernyataan bahwa seluruh rule terpenuhi.

---

## 6. Prasyarat dan Instalasi

### 6.1 Prasyarat

| Kebutuhan | Keterangan |
|---|---|
| Python | Versi 3.8 atau lebih baru |
| pip | Pengelola paket Python |
| Git | Untuk mengunduh repository |

Cek versi yang terpasang:

```
python --version
```

### 6.2 Instalasi

1. Unduh repository.

```
git clone https://github.com/ramarrk/programming-language-pracmatics.git
```

2. Masuk ke folder proyek.

```
cd programming-language-pragmatics/dsl-projects/kelas-2D/class-structure-validator
```

3. Pasang dependensi.

```
pip install -r requirements.txt
```

4. Pastikan Lark dapat dipakai.

```
python -c "import lark; print(lark.__version__)"
```

Perintah terakhir menampilkan nomor versi Lark apabila instalasi berhasil.

---

## 7. Cara Penggunaan

Seluruh perintah dijalankan dari dalam folder `class-structure-validator`. Program membaca `grammar.lark` menggunakan path relatif, sehingga menjalankannya dari folder lain akan menimbulkan error file tidak ditemukan.

### 7.1 Format Perintah

```
python main.py <file_dsl>
```

| Argumen | Keterangan |
|---|---|
| `<file_dsl>` | Path menuju file teks yang berisi deklarasi class |

Apabila program dijalankan tanpa argumen, program menampilkan petunjuk penggunaan.

### 7.2 Langkah Penggunaan

1. Tulis deklarasi class pada sebuah file, misalnya `contoh.dsl`.
2. Jalankan program dengan file tersebut sebagai argumen.
3. Baca hasilnya.

### 7.3 Arti Hasil Keluaran

| Keluaran | Arti |
|---|---|
| `SYNTAX ERROR ...` | Teks tidak sesuai grammar. Perbaiki penulisan pada baris yang ditunjuk. |
| `PARSE OK: sintaks sesuai grammar.` | Teks sesuai grammar. Struktur yang terbaca ditampilkan di bawahnya. |
| `Semua rule terpenuhi.` | Tidak ada pelanggaran rule. |
| `[Baris N] Rx: ...` | Terdapat pelanggaran rule Rx pada baris N. |

---

## 8. Contoh Masukan dan Keluaran

> Keluaran di bawah menunjukkan format laporan. Daftar token pada baris `Diharapkan` dihitung oleh Lark dan dapat sedikit berbeda pada lingkungan yang berbeda.

### 8.1 Contoh 1: Class Sesuai Seluruh Rule

Masukan (`test_cases/valid_1.dsl`):

```
class Mahasiswa {
    private String nama;
    private int umur;

    Mahasiswa(String nama, int umur) { }

    public String getNama() { }
    public void setNama(String nama) { }
}
```

Perintah:

```
python main.py test_cases/valid_1.dsl
```

Keluaran:

```
PARSE OK: sintaks sesuai grammar.
Class       : Mahasiswa (baris 1)
Atribut     : 2
  [Baris 2] private String nama
  [Baris 3] private int umur
Constructor : 1
  [Baris 5] Mahasiswa(String nama, int umur)
Method      : 2
  [Baris 7] public String getNama()
  [Baris 8] public void setNama(String nama)

Hasil validasi rule R1 sampai R5:
  Semua rule terpenuhi.
```

### 8.2 Contoh 2: Pelanggaran Rule pada Atribut

Masukan (`test_cases/invalid_2.dsl`):

```
class Buku {
    public String Judul;
    private int tahun;
    private int tahun;
}
```

Keluaran (bagian laporan rule):

```
Hasil validasi rule R1 sampai R5:
  [Baris 2] R2: Nama atribut 'Judul' harus camelCase.
  [Baris 2] R3: Atribut 'Judul' harus private.
  [Baris 4] R4: Atribut 'tahun' sudah dideklarasikan di baris 3.
  INVALID: 3 pelanggaran.
```

Sintaks pada contoh ini benar sehingga tahap parsing berhasil. Pelanggaran yang muncul berasal dari tahap semantic analysis.

### 8.3 Contoh 3: Kesalahan Sintaks

Masukan (`test_cases/invalid_5.dsl`), titik koma pada baris 2 tidak ada:

```
class Siswa {
    private String nama
}
```

Keluaran:

```
SYNTAX ERROR di baris 3, kolom 1
  3 | }
    ^
Ditemukan : '}'
Diharapkan: '(' atau ';'
Petunjuk  : Periksa apakah deklarasi atribut sudah diakhiri dengan ';'.
```

Parser melaporkan kesalahan pada token pertama yang tidak dapat diterima, yaitu `}` pada baris 3. Titik koma yang hilang berada pada baris sebelumnya.

---

## 9. Sintaks DSL

### 9.1 Bentuk Umum

```
class NamaClass {
    <member>
    <member>
    ...
}
```

### 9.2 Bentuk Member

| Member | Bentuk | Contoh |
|---|---|---|
| Atribut | `[modifier] tipe nama ;` | `private String nama;` |
| Constructor | `[modifier] NamaClass ( parameter ) { }` | `Mahasiswa(String nama) { }` |
| Method | `[modifier] tipeKembalian nama ( parameter ) { }` | `public int getUmur() { }` |
| Parameter | `tipe nama`, dipisahkan koma | `String nama, int umur` |

### 9.3 Ketentuan Penulisan

1. Modifier yang dikenal adalah `public`, `private`, dan `protected`. Modifier bersifat opsional pada tahap sintaks.
2. Kata `class`, `public`, `private`, dan `protected` tidak dapat dipakai sebagai nama.
3. Badan constructor dan method ditulis kosong dengan `{ }`.
4. Spasi, tab, dan baris baru bebas digunakan untuk mengatur tata letak.
5. Constructor dibedakan dari method melalui jumlah identifier sebelum tanda kurung buka. Constructor memiliki satu identifier, sedangkan method memiliki dua identifier.

### 9.4 Grammar

Grammar lengkap tersimpan pada [grammar.lark](grammar.lark). Penjelasan setiap produksi tersedia pada Bagian 4 dokumen [docs/rancangan-dsl.md](docs/rancangan-dsl.md).

```
start: "class" IDENT "{" member* "}"

?member: attribute | constructor | method

attribute: [MODIFIER] IDENT IDENT ";"
constructor: [MODIFIER] IDENT "(" [params] ")" "{" "}"
method: [MODIFIER] IDENT IDENT "(" [params] ")" "{" "}"

params: param ("," param)*
param: IDENT IDENT

MODIFIER: "public" | "private" | "protected"
IDENT: /(?!(public|private|protected|class)\b)[A-Za-z_][A-Za-z0-9_]*/

%import common.WS
%ignore WS
```

---

## 10. Struktur Folder

```
class-structure-validator/
├── README.md                  Dokumentasi proyek (file ini)
├── requirements.txt           Daftar dependensi Python
├── .gitignore                 Daftar berkas yang tidak ikut dikirim ke Git
├── grammar.lark               Grammar DSL dalam format Lark
├── main.py                    Parser, laporan error, dan validasi rule
├── docs/
│   └── rancangan-dsl.md       Rancangan DSL: latar belakang, acuan, grammar, rule
└── test_cases/
```

Struktur ini memenuhi struktur minimal yang diwajibkan pada deskripsi tugas, yaitu `README.md`, `grammar.lark`, `main.py`, `test_cases/test_cases.md`, dan `docs/rancangan-dsl.md`.

---

## 11. Pengujian

Bagian ini akan dilengkapi setelah seluruh rule dan kasus uji selesai.

---

## 12. Status Pengembangan

| Komponen | Status |
|---|---|
| Kerangka proyek dan struktur folder | Selesai |
| Dokumen rancangan DSL (latar belakang, acuan, grammar, rule) | Selesai |
| Grammar (`grammar.lark`) | Selesai |
| Parsing dan laporan error sintaks | Selesai |
| Ringkasan struktur hasil parsing | Selesai |
| Rule R1 sampai R5 (class dan atribut) | Selesai |
| Rule R6 dan R7 (constructor) | Dalam pengembangan |
| Rule R8 sampai R10 (method dan parameter) | Dalam pengembangan |
| Kasus uji lengkap untuk seluruh rule | Dalam pengembangan |
| Bagian Implementasi dan Hasil Pengujian pada dokumen rancangan | Dalam pengembangan |

---

## 13. Batasan

DSL ini tidak mencakup hal-hal berikut:

1. Isi badan constructor dan method.
2. Pewarisan (`extends`) dan interface (`implements`).
3. Tipe generic dan tipe array.
4. Modifier selain `public`, `private`, dan `protected`, serta penggunaan lebih dari satu modifier pada satu member.
5. Anotasi, deklarasi `package`, dan `import`.
6. Pengecekan apakah sebuah tipe data tersedia di pustaka Java. Pemeriksaan hanya mencakup struktur dan penamaan.
7. Lebih dari satu class dalam satu file.

---

## 14. Referensi

1. Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., dan Bierman, G. The Java Language Specification, Java SE 21 Edition, Chapter 8: Classes. Oracle. https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html
2. Google. Google Java Style Guide. https://google.github.io/styleguide/javaguide.html
3. Oracle. The Java Tutorials: Controlling Access to Members of a Class. https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html
4. Lark Parsing Toolkit Documentation. https://lark-parser.readthedocs.io/