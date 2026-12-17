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

## 4. Rules Validasi

## 5. Implementasi

## 6. Hasil Pengujian