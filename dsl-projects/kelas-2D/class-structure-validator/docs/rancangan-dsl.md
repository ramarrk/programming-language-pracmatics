# Rancangan DSL: Class Structure Validator

## 1. Latar Belakang dan Tujuan
Kesalahan struktur class, seperti constructor yang namanya berbeda dari class,
atribut ganda, atau method ganda, baru terdeteksi saat kompilasi. DSL ini
memeriksa struktur class lebih awal dan menampilkan pesan error yang jelas
beserta nomor barisnya.

Tujuan:
- Memvalidasi struktur class, atribut, constructor, dan method.
- Memastikan penamaan mengikuti konvensi yang berlaku.

## 2. Praktik atau Standar Acuan
- Java Language Specification, Chapter 8 (Classes)
  https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html
- Google Java Style Guide, bagian 5 (Naming)
  https://google.github.io/styleguide/javaguide.html

Alasan pemilihan: JLS adalah spesifikasi resmi struktur class Java, sedangkan
Google Java Style Guide adalah acuan konvensi penamaan yang banyak dipakai.

## 3. Rancangan Grammar

DSL menerima satu deklarasi class. Di dalam class ada nol atau lebih member:
atribut, constructor, dan method.

Contoh sintaks:

    class Mahasiswa {
        private String nama;
        Mahasiswa(String nama) { }
        public String getNama() { }
    }

Struktur member:
- Atribut     : [modifier] tipe nama ;
- Constructor : [modifier] NamaClass ( parameter ) { }
- Method      : [modifier] tipeKembalian nama ( parameter ) { }
- Parameter   : tipe nama, dipisahkan koma

Modifier yang dikenal: public, private, protected.
Kata kunci class, public, private, dan protected tidak boleh dipakai sebagai nama.

## 4. Rules Validasi

| Rule | Isi | Acuan |
|---|---|---|
| R1 | Nama class PascalCase | Google Java Style 5.2.2 |
| R2 | Nama atribut camelCase | Google Java Style 5.2.5 |
| R3 | Atribut harus private | Prinsip encapsulation |
| R4 | Atribut tidak boleh duplikat | JLS 8.3 |
| R5 | Tipe atribut tidak boleh void | JLS 8.3 |
| R6 | Nama constructor sama dengan nama class | JLS 8.8 |
| R7 | Constructor tidak boleh punya signature sama | JLS 8.8.2 dan 8.4.2 |
| R8 | Nama method camelCase | Google Java Style 5.2.3 |
| R9 | Method tidak boleh punya signature sama | JLS 8.4 dan 8.4.2 |
| R10 | Nama parameter tidak boleh duplikat | JLS 8.4.1 |

Rule R1 sampai R10 diperiksa pada tahap semantic analysis, sedangkan bentuk
penulisan member diperiksa pada tahap parsing oleh grammar.

## 5. Implementasi

## 6. Hasil Pengujian