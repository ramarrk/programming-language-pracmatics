# Rancangan DSL: Class Structure Validator

## 1. Latar Belakang

Dalam pemrograman berorientasi objek, class menjadi unit utama yang menyusun sebuah program. Sebuah class terdiri atas atribut yang menyimpan data, constructor yang menginisialisasi objek, dan method yang mendefinisikan perilaku objek. Ketiga komponen ini harus ditulis mengikuti aturan bahasa pemrograman agar program dapat dikompilasi.

Kesalahan pada struktur class sering baru diketahui saat proses kompilasi. Contoh kesalahan tersebut adalah constructor yang namanya berbeda dari nama class, atribut yang dideklarasikan dua kali, dua method dengan signature yang sama, serta parameter dengan nama yang sama dalam satu daftar parameter. Pada program yang panjang, pesan dari compiler dapat muncul bersama banyak pesan lain sehingga penelusuran sumber kesalahan memerlukan waktu.

Selain aturan yang diperiksa compiler, terdapat konvensi penulisan yang tidak diperiksa oleh compiler tetapi menjadi standar kualitas kode. Konvensi tersebut mencakup penulisan nama class dengan PascalCase, penulisan nama atribut dan method dengan camelCase, serta penerapan prinsip encapsulation melalui atribut yang bersifat private.

Berdasarkan kebutuhan tersebut, dirancang sebuah Domain-Specific Language (DSL) bernama Class Structure Validator. DSL ini menerima deklarasi sebuah class dalam sintaks yang menyerupai Java, lalu memeriksa struktur class, atribut, constructor, dan method terhadap sekumpulan rule yang bersumber dari standar acuan. Hasil pemeriksaan ditampilkan bersama nomor baris dan penjelasan rule yang dilanggar.

## 2. Tujuan dan Ruang Lingkup

### 2.1 Tujuan

1. Memvalidasi struktur sebuah class, yang meliputi nama class, atribut, constructor, dan method.
2. Memastikan penamaan elemen class mengikuti konvensi yang ditetapkan oleh standar acuan.
3. Mendeteksi deklarasi ganda pada atribut, constructor, method, dan parameter.
4. Menampilkan hasil pemeriksaan dengan lokasi baris dan penjelasan rule yang dilanggar sehingga pengguna dapat memperbaiki kesalahan dengan cepat.

### 2.2 Ruang Lingkup

Elemen yang diperiksa oleh DSL ini adalah sebagai berikut.

1. Deklarasi satu class dengan nama tertentu.
2. Atribut beserta modifier, tipe, dan nama.
3. Constructor beserta modifier, nama, dan daftar parameter.
4. Method beserta modifier, tipe kembalian, nama, dan daftar parameter.
5. Parameter beserta tipe dan nama.

Elemen yang berada di luar ruang lingkup adalah isi badan constructor dan method, pewarisan (`extends`), interface (`implements`), generic, array, modifier `static`, `final`, dan `abstract`, anotasi, serta deklarasi `package` dan `import`. DSL juga tidak memeriksa apakah sebuah tipe data benar-benar tersedia di pustaka Java. Pemeriksaan hanya dilakukan terhadap struktur dan penamaan.

### 2.3 Alur Penggunaan

Pengguna menyiapkan sebuah berkas teks berekstensi `.dsl` yang berisi deklarasi class, kemudian menjalankan program dengan berkas tersebut sebagai masukan. Program bekerja dalam dua tahap. Tahap pertama adalah parsing, yaitu pemeriksaan kesesuaian teks dengan grammar. Jika teks sesuai, program menampilkan ringkasan struktur yang berhasil dibaca. Tahap kedua adalah semantic analysis, yaitu pemeriksaan rule terhadap struktur tersebut. Jika terdapat pelanggaran, program menampilkan daftar pelanggaran lengkap dengan nomor baris.

## 3. Praktik atau Standar Acuan

Rancangan rule pada DSL ini bersumber dari tiga acuan, yaitu spesifikasi bahasa Java, panduan gaya penulisan kode Java, dan prinsip encapsulation.

### 3.1 Java Language Specification (JLS) SE 21, Bab 8: Classes

JLS adalah dokumen resmi yang mendefinisikan sintaks dan semantik bahasa Java. Bab 8 membahas deklarasi class beserta anggotanya. Bagian yang menjadi dasar rule adalah sebagai berikut.

1. **Bagian 8.3 (Field Declarations)** menetapkan bahwa deklarasi dua field dengan nama yang sama dalam satu class merupakan compile-time error. Grammar tipe field pada bagian ini hanya memuat tipe primitif dan tipe reference, sehingga `void` tidak dapat menjadi tipe field.
2. **Bagian 8.4.1 (Formal Parameters)** menetapkan bahwa dua parameter dengan nama yang sama dalam satu deklarasi merupakan compile-time error.
3. **Bagian 8.4 dan 8.4.2 (Method Declarations dan Method Signature)** mendefinisikan signature method dan melarang dua method dengan signature yang override-equivalent dalam satu class.
4. **Bagian 8.8 (Constructor Declarations)** menetapkan bahwa nama pada deklarator constructor harus sama dengan simple name class yang memuatnya.
5. **Bagian 8.8.2 (Constructor Signature)** menetapkan bahwa mendeklarasikan dua constructor dengan signature yang override-equivalent dalam satu class merupakan compile-time error.

Sumber: https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html

### 3.2 Google Java Style Guide, Bagian 5.2 (Rules by identifier type)

Google Java Style Guide adalah panduan gaya penulisan kode Java yang digunakan secara luas dan memuat aturan penamaan yang dapat diperiksa secara otomatis. Bagian yang menjadi dasar rule adalah sebagai berikut.

1. **Bagian 5.2.2 (Class names)** mengatur nama class ditulis dalam UpperCamelCase.
2. **Bagian 5.2.3 (Method names)** mengatur nama method ditulis dalam lowerCamelCase.
3. **Bagian 5.2.5 (Non-constant field names)** mengatur nama field yang bukan konstanta ditulis dalam lowerCamelCase.

Sumber: https://google.github.io/styleguide/javaguide.html

### 3.3 Prinsip Encapsulation

Encapsulation adalah prinsip dalam pemrograman berorientasi objek yang menyembunyikan data internal sebuah objek dan hanya membuka akses melalui method. Penerapan prinsip ini pada Java dilakukan dengan menandai atribut sebagai `private`. Bahasa Java menyediakan modifier `private` pada JLS bagian 6.6 (Access Control), sedangkan kewajiban untuk menggunakannya pada setiap atribut merupakan keputusan desain yang bersumber dari prinsip ini. Oleh karena itu, Rule R3 mengacu pada prinsip encapsulation dan tidak mengacu pada bagian tertentu dari JLS.

Sumber: Oracle, The Java Tutorials, Controlling Access to Members of a Class. https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html

### 3.4 Alasan Pemilihan Acuan

JLS dipilih karena merupakan sumber otoritatif yang menentukan sebuah struktur class sah atau tidak. Seluruh rule tentang duplikasi dan kesesuaian nama constructor diturunkan dari ketentuan compile-time error pada dokumen ini. Google Java Style Guide dipilih karena aturan penamaannya tertulis eksplisit, mudah diterjemahkan menjadi pola pemeriksaan, dan menjadi acuan banyak proyek. Prinsip encapsulation dipilih karena menjadi dasar desain class yang baik dan dapat diperiksa langsung dari modifier atribut. Gabungan ketiga acuan ini memungkinkan DSL memeriksa dua jenis ketentuan, yaitu ketentuan yang wajib dipenuhi agar kode dapat dikompilasi dan ketentuan yang menjadi standar kualitas penulisan kode.

Keterkaitan setiap acuan dengan rule dijelaskan secara rinci pada Bagian 5.

## 4. Rancangan Grammar

### 4.1 Alat dan Notasi

Grammar ditulis dalam format EBNF yang dikenali oleh pustaka Lark pada Python dan disimpan pada berkas `grammar.lark`. Parser yang digunakan adalah Earley. Parser ini dipilih karena mampu menangani grammar yang memiliki beberapa produksi dengan awalan yang sama, seperti atribut, constructor, dan method pada DSL ini.

### 4.2 Contoh Program DSL

```
class Mahasiswa {
    private String nama;
    private int umur;

    Mahasiswa(String nama, int umur) { }

    public String getNama() { }
    public void setNama(String nama) { }
}
```

Program di atas berisi satu class dengan dua atribut, satu constructor, dan dua method. Badan constructor dan method ditulis kosong karena DSL hanya memeriksa struktur.

### 4.3 Grammar Lengkap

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

### 4.4 Penjelasan Produksi

| Produksi | Penjelasan |
|---|---|
| `start` | Titik awal grammar. Sebuah program terdiri atas kata kunci `class`, nama class, tanda `{`, nol atau lebih member, dan tanda `}`. |
| `member` | Setiap isi class dapat berupa atribut, constructor, atau method. Tanda `?` membuat node member tidak muncul pada pohon parse sehingga pohon langsung memuat jenis member yang sebenarnya. |
| `attribute` | Modifier yang bersifat opsional, diikuti dua identifier yang berturut-turut menyatakan tipe dan nama, lalu tanda `;`. |
| `constructor` | Modifier yang bersifat opsional, diikuti satu identifier sebagai nama, daftar parameter opsional dalam tanda kurung, dan badan kosong `{ }`. |
| `method` | Modifier yang bersifat opsional, diikuti dua identifier yang menyatakan tipe kembalian dan nama, daftar parameter opsional dalam tanda kurung, dan badan kosong `{ }`. |
| `params` | Satu atau lebih parameter yang dipisahkan tanda koma. |
| `param` | Dua identifier yang berturut-turut menyatakan tipe dan nama parameter. |

### 4.5 Penjelasan Terminal

| Terminal | Penjelasan |
|---|---|
| `MODIFIER` | Salah satu dari `public`, `private`, atau `protected`. |
| `IDENT` | Rangkaian huruf, angka, dan garis bawah yang diawali huruf atau garis bawah. Pola ini memuat pengecualian negatif (negative lookahead) sehingga kata kunci `public`, `private`, `protected`, dan `class` tidak dapat dibaca sebagai identifier. |
| `WS` | Karakter spasi, tab, dan baris baru. Terminal ini diabaikan oleh parser sehingga pengguna bebas mengatur tata letak penulisan. |

### 4.6 Keputusan Perancangan

1. **Pembedaan constructor dan method.** Constructor tidak memiliki tipe kembalian sehingga hanya memuat satu identifier sebelum tanda kurung buka. Method memuat dua identifier. Perbedaan jumlah identifier ini cukup bagi parser untuk membedakan keduanya tanpa tambahan kata kunci.
2. **Pembedaan atribut dan method.** Atribut diakhiri tanda `;` dan method diakhiri tanda kurung beserta badan. Kedua jenis ini sama-sama diawali modifier opsional dan dua identifier.
3. **Pemisahan pemeriksaan sintaks dan semantik.** Grammar hanya memeriksa bentuk penulisan. Ketentuan seperti kesesuaian nama constructor, penamaan, dan duplikasi diperiksa pada tahap semantic analysis. Pemisahan ini membuat grammar tetap sederhana dan membuat setiap rule dapat dilaporkan dengan pesan yang spesifik.
4. **Tipe `void` pada atribut.** Grammar menerima `void` sebagai identifier biasa, sehingga atribut bertipe `void` lolos tahap parsing. Penolakannya dilakukan pada Rule R5 di tahap semantic analysis.
5. **Badan kosong.** Badan constructor dan method dibatasi menjadi `{ }` karena DSL hanya bertujuan memeriksa struktur.

### 4.7 Keterbatasan Grammar

Grammar belum mendukung tipe generic, tipe array, modifier selain tiga modifier akses, lebih dari satu modifier pada satu member, pewarisan, interface, anotasi, dan isi badan method. Keterbatasan ini sesuai dengan ruang lingkup pada Bagian 2.2.

## 5. Rules Validasi

### 5.1 Tahap Pemeriksaan

Pemeriksaan dilakukan dalam dua tahap. Pada tahap parsing, grammar memeriksa bentuk penulisan dan melaporkan kesalahan sintaks beserta posisi baris, kolom, token yang ditemukan, dan token yang diharapkan. Pada tahap semantic analysis, rule R1 sampai R10 memeriksa pohon parse yang sudah terbentuk. Semantic analysis hanya berjalan apabila tahap parsing berhasil.

### 5.2 Daftar Rule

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

### 5.3 Definisi Pola Penamaan

1. **PascalCase** diperiksa dengan pola `^[A-Z][A-Za-z0-9]*$`, yaitu diawali huruf kapital dan hanya memuat huruf serta angka.
2. **camelCase** diperiksa dengan pola `^[a-z][A-Za-z0-9]*$`, yaitu diawali huruf kecil dan hanya memuat huruf serta angka.

Nama yang memuat garis bawah dinyatakan melanggar kedua pola karena Google Java Style Guide bagian 5.1 membatasi identifier pada huruf dan angka ASCII untuk kasus yang dibahas pada DSL ini.

### 5.4 Rincian Rule

**R1: Nama class harus PascalCase**

- Ketentuan: nama class diawali huruf kapital dan setiap kata dalam nama diawali huruf kapital.
- Pelanggaran: nama class tidak sesuai pola PascalCase.
- Contoh pelanggaran: `class mahasiswa { }`
- Contoh sesuai: `class Mahasiswa { }`
- Pesan: `R1: Nama class 'mahasiswa' harus PascalCase.`

**R2: Nama atribut harus camelCase**

- Ketentuan: nama atribut diawali huruf kecil dan setiap kata berikutnya diawali huruf kapital.
- Pelanggaran: nama atribut tidak sesuai pola camelCase.
- Contoh pelanggaran: `private String Judul;`
- Contoh sesuai: `private String judul;`
- Pesan: `R2: Nama atribut 'Judul' harus camelCase.`

**R3: Atribut harus private**

- Ketentuan: setiap atribut menggunakan modifier `private` agar data terlindungi dari akses langsung.
- Pelanggaran: atribut memakai modifier `public` atau `protected`, atau tidak memakai modifier sama sekali.
- Contoh pelanggaran: `public String judul;`
- Contoh sesuai: `private String judul;`
- Pesan: `R3: Atribut 'judul' harus private.`

**R4: Atribut tidak boleh duplikat**

- Ketentuan: setiap nama atribut hanya dideklarasikan satu kali dalam satu class.
- Pelanggaran: nama atribut yang sama muncul lebih dari satu kali.
- Contoh pelanggaran: `private int tahun;` dan `private int tahun;`
- Pesan: `R4: Atribut 'tahun' sudah dideklarasikan di baris 3.`

**R5: Tipe atribut tidak boleh void**

- Ketentuan: atribut menyimpan data sehingga tipenya harus tipe primitif atau tipe reference.
- Pelanggaran: tipe atribut adalah `void`.
- Contoh pelanggaran: `private void data;`
- Contoh sesuai: `private int data;`
- Pesan: `R5: Tipe atribut 'data' tidak boleh void.`

**R6: Nama constructor harus sama dengan nama class**

- Ketentuan: constructor ditulis dengan nama yang sama persis dengan nama class, termasuk huruf besar dan kecil.
- Pelanggaran: nama constructor berbeda dari nama class.
- Contoh pelanggaran: pada `class Mobil`, constructor ditulis `Motor(String merk) { }`
- Contoh sesuai: `Mobil(String merk) { }`
- Pesan: `R6: Constructor 'Motor' harus bernama sama dengan class 'Mobil'.`

**R7: Constructor tidak boleh memiliki signature yang sama**

- Ketentuan: signature constructor ditentukan oleh urutan tipe parameter. Nama parameter tidak termasuk dalam signature. Dua constructor dalam satu class harus memiliki urutan tipe parameter yang berbeda.
- Pelanggaran: dua constructor memiliki urutan tipe parameter yang sama.
- Contoh pelanggaran: `Mobil(String merk) { }` dan `Mobil(String warna) { }`
- Contoh sesuai: `Mobil(String merk) { }` dan `Mobil(String merk, int tahun) { }`
- Pesan: `R7: Constructor dengan parameter (String) sudah dideklarasikan di baris 5.`

**R8: Nama method harus camelCase**

- Ketentuan: nama method diawali huruf kecil dan setiap kata berikutnya diawali huruf kapital.
- Pelanggaran: nama method tidak sesuai pola camelCase.
- Contoh pelanggaran: `public void Setor(double jumlah) { }`
- Contoh sesuai: `public void setor(double jumlah) { }`
- Pesan: `R8: Nama method 'Setor' harus camelCase.`

**R9: Method tidak boleh memiliki signature yang sama**

- Ketentuan: signature method ditentukan oleh nama method dan urutan tipe parameter. Tipe kembalian tidak termasuk dalam signature. Dua method dengan nama yang sama diperbolehkan apabila urutan tipe parameternya berbeda (overloading).
- Pelanggaran: dua method memiliki nama dan urutan tipe parameter yang sama.
- Contoh pelanggaran: `public double getSaldo() { }` dan `public double getSaldo() { }`
- Contoh sesuai: `public double getSaldo() { }` dan `public double getSaldo(int bulan) { }`
- Pesan: `R9: Method 'getSaldo()' sudah dideklarasikan di baris 5.`

**R10: Nama parameter tidak boleh duplikat**

- Ketentuan: dalam satu daftar parameter, setiap nama parameter hanya muncul satu kali. Rule ini berlaku untuk constructor dan method.
- Pelanggaran: dua parameter dalam satu daftar memiliki nama yang sama.
- Contoh pelanggaran: `public void setor(double jumlah, double jumlah) { }`
- Contoh sesuai: `public void setor(double jumlah, double bunga) { }`
- Pesan: `R10: Parameter 'jumlah' duplikat pada method 'setor'.`

### 5.5 Format Pelaporan

Setiap pelanggaran dilaporkan dalam satu baris dengan format `[Baris N] Rx: pesan`. Daftar pelanggaran diurutkan berdasarkan nomor baris. Di akhir laporan ditampilkan jumlah pelanggaran. Apabila tidak terdapat pelanggaran, program menampilkan pernyataan bahwa seluruh rule terpenuhi.

## 6. Implementasi

## 7. Hasil Pengujian

## Daftar Pustaka

1. Gosling, J., Joy, B., Steele, G., Bracha, G., Buckley, A., Smith, D., dan Bierman, G. The Java Language Specification, Java SE 21 Edition, Chapter 8: Classes. Oracle. https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html
2. Google. Google Java Style Guide. https://google.github.io/styleguide/javaguide.html
3. Oracle. The Java Tutorials: Controlling Access to Members of a Class. https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html
4. Lark Parsing Toolkit Documentation. https://lark-parser.readthedocs.io/