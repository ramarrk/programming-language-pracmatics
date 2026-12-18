# Rancangan DSL Class Structure Validator

## Informasi Dokumen

| Keterangan | Isi |
|---|---|
| Nama DSL | Class Structure Validator |
| Mata kuliah | Programming Language Pragmatics Praktik, Evaluasi Akhir Semester (EAS) |
| Institusi | Program Studi Sarjana Terapan Teknik Informatika, Politeknik Negeri Bandung, 2026 |
| Nama Kelompok | Kelompok 8 |
| Anggota Kelompok | Julfi Al Fikri Abdillah (251524107), M. Ramadhan Kurniawan (251524111) |
| Kelas | 2D |
| Topik | Memvalidasi struktur class, atribut, constructor, dan method |
| Implementasi | Python 3 dan pustaka Lark |
| Lokasi proyek | `dsl-projects/kelas-2D/class-structure-validator/` |
| Berkas terkait | `README.md`, `grammar.lark`, `main.py`, `test_cases/test_cases.md`, `docs/rancangan-dsl.md` |


## Ringkasan

Class Structure Validator merupakan Domain-Specific Language (DSL) untuk memeriksa kerangka `class` menggunakan subset sintaks deklarasi Java. Bahasa ini menerima satu deklarasi class yang memuat atribut, constructor, dan method sesuai batas grammar yang ditetapkan. Program membaca teks tersebut dan menjalankan dua tahap pemeriksaan. Parsing memastikan susunan deklarasi sesuai dengan grammar DSL, sedangkan semantic analysis memeriksa struktur yang terbentuk terhadap sepuluh rule validasi.

Rule validasi mengacu pada Java Language Specification (JLS) dan prinsip encapsulation. Google Java Style Guide digunakan sebagai acuan pendukung untuk menetapkan sejumlah batas bahasa dan keputusan perancangan, tanpa menjadi sumber rule validasi. Hasil pemeriksaan disajikan dalam laporan per rule yang mencantumkan status pemenuhan, nomor baris tempat pelanggaran ditemukan, dan penjelasan mengenai masalah yang perlu diperbaiki. Ruang lingkup, acuan, grammar, dan rule saling terhubung sehingga setiap pemeriksaan memiliki dasar yang dapat ditelusuri.

## Panduan Membaca Dokumen

| Bagian | Isi | Pertanyaan yang dijawab |
|---|---|---|
| 1. Latar Belakang | Masalah, alat yang sudah ada, celah, alasan memilih topik | Mengapa DSL ini dibuat |
| 2. Tujuan dan Ruang Lingkup | Tujuan, kriteria ruang lingkup, elemen yang termasuk dan tidak termasuk beserta alasannya | Apa yang diperiksa dan mengapa hanya itu |
| 3. Praktik dan Standar Acuan | Kriteria pemilihan, acuan yang digunakan beserta status dan ruang lingkupnya, alternatif acuan, matriks keterlacakan | Dari mana rule berasal dan seberapa dapat dipercaya |
| 4. Rancangan DSL | Karakteristik, konsep, elemen, ketentuan leksikal, model pemrosesan, keputusan beserta alternatif | Seperti apa bahasanya dan mengapa dirancang demikian |
| 5. Rancangan Grammar | Grammar formal dan alasan bentuknya | Bagaimana bahasa dituliskan secara formal |
| 6. Rules Validasi | Dasar penyusunan, daftar rule, rincian per rule, format keluaran | Apa saja yang diperiksa dan bagaimana dilaporkan |
| 7. Implementasi | Struktur program | Bagaimana rancangan diwujudkan |
| 8. Hasil Pengujian | Hasil kasus uji | Apakah rancangan berjalan sesuai rencana |
| Lampiran A | Glosarium | Apa arti istilah yang dipakai |

Kode rujukan menghubungkan tujuan, kriteria, kebutuhan, keputusan perancangan, grammar, dan rule validasi. Setiap kode memiliki cakupan tertentu agar hubungan antarbagian dapat ditelusuri secara konsisten.

| Kode | Arti |
|---|---|
| T1 sampai T4 | Tujuan (Bagian 2.1) |
| S1 sampai S5 | Kriteria penentuan ruang lingkup (Bagian 2.2) |
| A1 sampai A5 | Kriteria pemilihan acuan (Bagian 3.1) |
| KF, KN | Kebutuhan fungsional dan non-fungsional (Bagian 4.3) |
| KP1 sampai KP13 | Keputusan perancangan DSL (Bagian 4.14) |
| GD1 sampai GD6 | Keputusan perancangan grammar (Bagian 5.6) |
| R1 sampai R10 | Rule validasi (Bagian 6) |

---

## 1. Latar Belakang

### 1.1 Struktur Class

Dalam pemrograman berorientasi objek, class merupakan unit utama yang mengelompokkan data dan perilaku suatu objek. Sebuah class umumnya memuat atribut untuk menyimpan data, constructor untuk menginisialisasi objek ketika dibuat, serta method untuk mendefinisikan perilaku objek. Ketiga komponen tersebut mengikuti aturan deklarasi yang ditetapkan oleh bahasa pemrograman. Pada Java, sebagian aturan bersifat wajib sehingga pelanggarannya dapat menyebabkan program ditolak pada saat kompilasi.

### 1.2 Masalah

Kesalahan yang berkaitan dengan struktur class dapat dikelompokkan menjadi dua jenis berdasarkan sifat pelanggarannya. Perbedaan tersebut terletak pada apakah aturan merupakan ketentuan wajib bahasa yang diperiksa compiler atau prinsip desain yang perlu dinilai ketika struktur class ditinjau.

| Jenis Masalah | Penjelasan | Contoh | Waktu Diketahui |
|---|---|---|---|
| Pelanggaran ketentuan bahasa | Ketentuan JLS yang menyebabkan compile-time error | Constructor bernama berbeda dari class, atribut dideklarasikan dua kali, dua method dengan signature sama, dua parameter bernama sama, tipe `void` pada parameter, kata kunci dipakai sebagai nama | Saat kompilasi |
| Pelanggaran prinsip desain | Atribut dapat diakses langsung dari luar class sehingga data tidak terlindungi. Compiler tidak menolaknya | `public String judul;` | Saat review desain |

Pada program yang terdiri atas banyak deklarasi dan bagian kode, pesan kesalahan compiler dapat muncul bersamaan dengan pesan lain sehingga pengguna perlu menelusuri kembali deklarasi yang berkaitan untuk menemukan sumber masalah struktural. Sementara itu, pelanggaran prinsip desain seperti pembatasan akses atribut tidak selalu dianggap sebagai kesalahan oleh compiler. Program tetap dapat dikompilasi meskipun struktur tersebut kurang melindungi data internal class. Kedua jenis masalah ini membutuhkan bentuk pemeriksaan yang berbeda.

### 1.3 Cara yang Sudah Ada

| Cara | Yang Diperiksa | Keterbatasan untuk kebutuhan ini |
|---|---|---|
| Compiler Java (`javac`) | Pelanggaran ketentuan JLS | Memerlukan berkas Java yang lengkap dan dapat diurai. Prinsip desain tidak diperiksa |
| Alat analisis statis seperti Checkstyle | Visibilitas dan aspek gaya penulisan, dengan konfigurasi untuk Google Style dan Sun Code Conventions | Bekerja pada berkas Java lengkap dan memerlukan konfigurasi. Laporan tidak disusun per rule dengan acuan yang tercatat pada setiap rule |
| Inspeksi pada IDE | Sebagian pelanggaran sebagai peringatan saat menulis | Bergantung pada IDE dan konfigurasi pengguna |
| Review manual | Seluruh jenis sesuai ketelitian pemeriksa | Memerlukan waktu dan hasilnya tidak konsisten antarpemeriksa |

### 1.4 Celah dan Posisi DSL

DSL ini mengisi kebutuhan pemeriksaan kerangka class yang masih berupa deklarasi tanpa body. Program menyusun laporan berdasarkan masing-masing rule dan menghubungkan setiap pelanggaran dengan acuan yang mendasarinya. Pendekatan tersebut membantu pengguna menemukan letak masalah sekaligus memahami alasan suatu deklarasi dinyatakan melanggar ketentuan tertentu. Proses pengembangannya juga menjadi sarana untuk menerapkan konsep perancangan bahasa melalui penyusunan grammar, parsing, dan semantic analysis.

DSL ini tidak dimaksudkan untuk menggantikan compiler Java maupun Checkstyle. Cakupannya dibatasi pada keabsahan struktur dan penerapan encapsulation terhadap elemen utama class. Karena itu, hasil pemeriksaan berfokus pada kerangka class dan tidak mencakup seluruh kemampuan analisis yang tersedia pada perangkat pengembangan Java.

### 1.5 Dasar Penetapan Topik

Topik pemeriksaan struktur class, atribut, constructor, dan method telah ditetapkan dalam penugasan EAS. Penugasan mewajibkan setiap kelompok mengembangkan satu proyek DSL dan menyertakan grammar, implementasi menggunakan Python dan Lark, semantic analysis, test cases valid dan tidak valid, serta hasil pengujian. Oleh karena itu, bentuk pengerjaan proyek mengikuti ketentuan tugas yang telah ditetapkan.

Struktur class sesuai dengan materi perancangan bahasa karena memiliki modifier opsional, daftar member dan parameter yang dapat berulang, serta tiga jenis member dengan bentuk deklarasi yang berbeda. Topik ini juga memuat rule yang memerlukan perbandingan antar elemen, seperti kesesuaian nama constructor dengan nama class dan pendeteksian deklarasi duplikat. Pemeriksaan semacam itu tidak dapat dinyatakan hanya melalui grammar dan perlu dilakukan pada tahap semantic analysis. Dengan karakteristik tersebut, struktur class menyediakan ruang yang cukup untuk memperlihatkan hubungan antara grammar dan semantic analysis dalam satu proyek.

---

## 2. Tujuan dan Ruang Lingkup

### 2.1 Tujuan

| Kode | Tujuan | Alasan | Wujud pada Rancangan |
|---|---|---|---|
| T1 | Memvalidasi struktur class, atribut, constructor, dan method | Merupakan topik penugasan | Rule R1 sampai R10 |
| T2 | Memastikan atribut terlindungi sesuai prinsip encapsulation | Akses langsung ke atribut tidak ditolak compiler tetapi melemahkan perlindungan data | R1 |
| T3 | Mendeteksi deklarasi ganda, ketidaksesuaian nama constructor, tipe yang tidak valid, dan kata kunci yang dipakai sebagai nama atau tipe | Merupakan kesalahan yang menyebabkan compile-time error | R2 sampai R10 |
| T4 | Melaporkan hasil dengan lokasi baris, rule, dan penjelasan | Pengguna dapat memperbaiki masukan tanpa membaca kode program | Rancangan keluaran (Bagian 6.6) |

### 2.2 Dasar Penentuan Ruang Lingkup

Ruang lingkup DSL ditetapkan menggunakan lima kriteria. Penilaian mempertimbangkan relevansi elemen terhadap topik, ketersediaan acuan tertulis, kemampuan memeriksanya dari struktur deklarasi, kontribusinya terhadap penerapan grammar dan semantic analysis, serta kelayakan implementasi dan pengujian dalam waktu pengerjaan tugas. Elemen yang sesuai dengan kriteria relevan dimasukkan ke dalam rancangan, sedangkan elemen yang tidak memenuhi kriteria tertentu dikeluarkan atau dicatat sebagai kemungkinan pengembangan.

| Kode | Kriteria | Penjelasan |
|---|---|---|
| S1 | Sesuai topik | Elemen disebut pada topik penugasan atau diperlukan oleh elemen yang disebut |
| S2 | Didukung acuan | Terdapat ketentuan tertulis pada acuan yang dapat dijadikan rule |
| S3 | Dapat diperiksa dari struktur deklarasi | Pemeriksaan tidak memerlukan parser untuk isi body atau pengetahuan pustaka Java |
| S4 | Menunjukkan grammar dan semantic analysis | Elemen membantu memperlihatkan pemeriksaan bentuk penulisan dan pemeriksaan makna |
| S5 | Dapat diselesaikan dan diuji penuh | Dapat dirancang, diimplementasikan, dan diuji dalam waktu pengerjaan tugas |

### 2.3 Elemen yang Termasuk

| Elemen | Yang Diperiksa | Alasan Dimasukkan | Kriteria |
|---|---|---|---|
| Deklarasi class | Nama class dan modifier `public` | Menjadi wadah elemen lain dan menjadi pembanding nama constructor pada R4 | S1, S4 |
| Atribut | Modifier, tipe, nama | Disebut langsung pada topik. Memiliki ketentuan akses, duplikasi, dan tipe | S1, S2 |
| Constructor | Modifier, nama, parameter | Disebut langsung pada topik. Ketentuan nama sama dengan class memerlukan perbandingan antar elemen | S1, S2, S4 |
| Method | Modifier, return type, nama, parameter | Disebut langsung pada topik. Memiliki ketentuan signature | S1, S2 |
| Parameter | Tipe dan nama | Menjadi bagian constructor dan method serta dasar pembentukan signature | S2, S3 |
| Modifier akses | `public`, `private`, `protected` | Diperlukan untuk R1 dan merupakan bagian deklarasi member pada JLS 6.6 | S2 |
| Identifier pada posisi nama dan posisi tipe | Bukan kata kunci Java | Diperlukan untuk R9 dan R10 karena JLS melarang kata kunci menjadi identifier | S2, S3 |
| Nomor baris | Lokasi setiap elemen | Diperlukan agar pelanggaran dilaporkan dengan lokasi yang tepat | S4 |

### 2.4 Elemen yang Tidak Termasuk

| Elemen | Alasan Tidak Dimasukkan | Kriteria yang Tidak Terpenuhi | Kemungkinan Pengembangan |
|---|---|---|---|
| Konvensi penamaan (PascalCase, camelCase, UPPER_SNAKE_CASE) | Penamaan tidak menentukan keabsahan struktur sehingga tidak diperlukan untuk memeriksa class, atribut, constructor, dan method. Nama hanya diperiksa bentuk identifiernya, bukan kata kunci, serta perbandingannya untuk duplikasi dan kesesuaian constructor | S1 | Opsional |
| Isi body constructor dan method | Topik menyangkut struktur. Mengurai statement dan ekspresi memerlukan grammar yang jauh lebih besar dan rule yang tidak berhubungan dengan struktur class. Body ditulis `{ }` | S3, S5 | Parser untuk statement dan ekspresi |
| Initial value atribut (`= nilai`) | Memerlukan grammar ekspresi dan tidak memengaruhi rule yang diperiksa, yaitu modifier, tipe, dan nama | S3, S5 | Initial value berupa literal sederhana |
| Beberapa variabel dalam satu deklarasi (`int a, b;`) | Google Java Style Guide 4.8.2.1 menetapkan satu variabel per deklarasi sehingga DSL sejalan dengan acuan | Tidak berlaku. Pengecualian ini mengikuti acuan | Tidak direncanakan |
| Inheritance (`extends`) dan interface (`implements`) | Menambah rule seperti override dan method abstract yang tidak disebut pada topik | S1, S5 | Ya |
| Generic dan array | Tipe menjadi struktur bersarang sehingga grammar menjadi rekursif dan pemeriksaan tipe parameter lebih rumit | S5 | Ya |
| Modifier `static`, `final`, `abstract`, dan lebih dari satu modifier pada satu member | Mengubah makna rule, misalnya konstanta tidak lagi wajib `private`, dan menambah rule urutan modifier (Google Java Style Guide 4.8.7) | S5 | Ya |
| Anotasi | Tidak memengaruhi struktur yang diperiksa | S1 | Opsional |
| Deklarasi `package` dan `import` | Berada di luar deklarasi class dan tidak memengaruhi rule | S1 | Opsional |
| Class bersarang dan beberapa class per berkas | Google Java Style Guide 3.4.1 menetapkan satu top-level class per berkas. Class bersarang memerlukan grammar rekursif dan pelingkupan nama | S5 | Ya |
| Enum, record, dan interface | Memiliki aturan sendiri (JLS 8.9 dan 8.10) di luar topik class biasa | S1, S5 | Ya |
| Komentar | Tidak memengaruhi struktur. Dapat ditambahkan dengan satu direktif abaikan pada grammar ketika dibutuhkan | S1 | Ya, mudah |
| Pemeriksaan ketersediaan tipe | Memerlukan pengetahuan pustaka Java dan class lain | S3, S5 | Tidak direncanakan |
| Pemeriksaan format penulisan (indentasi, spasi, panjang baris, Javadoc) | Menyangkut tampilan teks sedangkan spasi diabaikan oleh grammar | S1 | Tidak direncanakan |

### 2.5 Perlakuan terhadap Elemen di Luar Ruang Lingkup

Grammar DSL hanya mengenali elemen yang telah ditetapkan sebagai bagian dari ruang lingkup pada Bagian 2.3. Masukan yang memuat fitur di luar cakupan tersebut, seperti deklarasi `extends` atau initial value atribut, tidak akan cocok dengan grammar dan dilaporkan sebagai syntax error. Pada rancangan saat ini, laporan tersebut belum membedakan kesalahan penulisan dari penggunaan fitur Java yang memang belum didukung. Keterbatasan ini dicatat pada Bagian 4.15.

### 2.6 Alur Penggunaan

1. Pengguna menyiapkan berkas teks berekstensi `.dsl` yang berisi satu deklarasi class.
2. Pengguna menjalankan program dengan berkas tersebut sebagai argumen.
3. Program memeriksa kesesuaian teks dengan grammar (parsing). Apabila tidak sesuai program menampilkan laporan syntax error dan berhenti.
4. Apabila sesuai program menampilkan ringkasan struktur yang terbaca.
5. Program menjalankan seluruh rule (semantic analysis) dan menampilkan hasil per rule.

---

## 3. Praktik dan Standar Acuan

### 3.1 Peran Acuan dan Kriteria Pemilihan

Acuan menjadi dasar penyusunan rule validasi. Penggunaan dokumen yang dapat diperiksa secara terbuka membuat setiap keputusan validasi memiliki landasan yang jelas dan dapat ditelusuri oleh pihak lain. Pemilihan acuan mempertimbangkan lima kriteria yang mencakup otoritas penerbit, kemudahan verifikasi, kejelasan ketentuan, relevansi dengan topik, dan kemutakhiran dokumen.

| Kode | Kriteria | Penjelasan |
|---|---|---|
| A1 | Otoritas | Diterbitkan oleh pemilik bahasa atau organisasi yang dikenal dan statusnya dapat dijelaskan |
| A2 | Dapat diverifikasi | Tersedia untuk umum dan bagian ketentuannya bernomor |
| A3 | Eksplisit | Ketentuan ditulis cukup jelas untuk diterjemahkan menjadi pemeriksaan otomatis |
| A4 | Relevan | Menyangkut class, atribut, constructor, atau method pada Java |
| A5 | Mutakhir | Masih dipelihara atau mencakup versi Java yang digunakan |

### 3.2 Acuan yang Dipakai dan Statusnya

| Acuan | Penerbit | Jenis Dokumen | Ruang Lingkup Acuan | Status | Dipakai untuk |
|---|---|---|---|---|---|
| Java Language Specification (JLS) SE 21, Bab 3, Bab 6, dan Bab 8 | Oracle | Spesifikasi bahasa | Seluruh bahasa Java. DSL hanya memakai struktur leksikal identifier, akses, field, method, dan constructor | Spesifikasi resmi bahasa Java. Ketentuan bertanda compile-time error bersifat wajib | R2 sampai R10 (wajib) dan definisi makna `private` pada R1 |
| Prinsip encapsulation, bersumber dari Oracle Java Tutorials, Oracle Code Conventions 10.1, dan SEI CERT OBJ01-J | Oracle dan SEI Carnegie Mellon | Dokumentasi resmi, konvensi, dan standar pengkodean aman | Pembatasan akses field dan pelindungan invarian class | Dokumentasi resmi (tutorial), arsip yang tidak dipelihara (Code Conventions), standar pengkodean aman (CERT) | R1 |
| Google Java Style Guide | Google | Panduan gaya penulisan kode | Format sumber, struktur berkas, penamaan, dan praktik pemrograman. DSL hanya memakai struktur berkas, satu variabel per deklarasi, urutan modifier, pengodean, dan bentuk identifier | Standar internal Google yang dipublikasikan terbuka. Bukan standar formal ISO atau IEEE | Pendukung keputusan perancangan (KP2, KP10, KP11, Bagian 2.4, Bagian 4.10). Tidak menjadi sumber rule |

### 3.3 Acuan 1 Java Language Specification (JLS) SE 21

JLS menjadi acuan utama karena diterbitkan oleh pemilik bahasa, memiliki bab dan bagian bernomor yang dapat diverifikasi, relevan dengan struktur class yang diperiksa, serta tersedia dalam edisi Java SE 21. Dengan dasar tersebut, ketentuan JLS dapat ditelusuri langsung ke rule yang memeriksa deklarasi atribut, constructor, method, parameter, dan identifier.

| Bagian JLS | Ketentuan yang Dipakai | Dipakai pada |
|---|---|---|
| 3.8 Identifiers | Identifier adalah rangkaian huruf dan angka Java yang bukan kata kunci, boolean literal, atau null literal | R9, R10 |
| 3.9 Keywords | Memuat daftar kata kunci yang tidak boleh menjadi identifier | R9, R10 |
| 3.10.3 Boolean Literals dan 3.10.8 The Null Literal | `true`, `false`, dan `null` adalah literal sehingga tidak boleh menjadi identifier | R9, R10 |
| 6.6 Access Control | Menjelaskan arti tingkat akses. Member `private` hanya dapat diakses di dalam body top-level class yang memuat deklarasinya | R1 (definisi makna `private`) |
| 8.1.1 Class Modifiers | Modifier `protected` dan `private` hanya berlaku untuk member class. Modifier `public` berlaku untuk class paling luar | Grammar (`CLASS_MODIFIER`) |
| 8.3 Field Declarations | Dua field dengan nama sama dalam satu class adalah compile-time error. Tipe field adalah tipe primitif atau reference dan `void` tidak termasuk | R2, R3, R10 |
| 8.4 Method Declarations dan 8.4.2 Method Signature | Mendefinisikan signature method. Dua method dengan signature override-equivalent dalam satu class adalah compile-time error. Hasil method berupa tipe atau `void` | R6, R10 |
| 8.4.1 Formal Parameters | Dua parameter dengan nama sama dalam satu deklarasi adalah compile-time error. Tipe parameter formal adalah tipe primitif atau reference sehingga `void` tidak termasuk | R7, R8, R10 |
| 8.8 Constructor Declarations | Nama pada deklarator constructor harus sama dengan nama sederhana class yang memuatnya | R4 |
| 8.8.2 Constructor Signature | Dua constructor dengan signature override-equivalent dalam satu class adalah compile-time error | R5 |

Sumber yang digunakan dapat diakses melalui tautan berikut.

- https://docs.oracle.com/javase/specs/jls/se21/html/jls-3.html
- https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html
- https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html

### 3.4 Acuan 2 Prinsip Encapsulation

Encapsulation merupakan prinsip yang membatasi akses langsung terhadap data internal objek dan menyediakan akses melalui method yang sesuai. Dalam Java, salah satu penerapannya adalah menggunakan modifier `private` pada atribut agar data internal tidak dapat diakses secara bebas dari luar class. Rule R1 mengacu pada tiga dokumen berikut yang memiliki status dan cakupan berbeda.

| Sumber | Status | Isi yang Relevan |
|---|---|---|
| Oracle Java Tutorials, Controlling Access to Members of a Class | Dokumentasi resmi Oracle | Gunakan tingkat akses paling ketat yang masuk akal dan gunakan `private` kecuali ada alasan kuat. Hindari field `public` kecuali konstanta |
| Oracle Code Conventions for the Java Programming Language, bagian 10.1 | Dokumen arsip dengan revisi terakhir 20 April 1999 dan tidak dipelihara | Jangan menjadikan variabel instance atau class `public` tanpa alasan yang baik. Class yang pada dasarnya hanya struktur data tanpa perilaku boleh memakai field `public` |
| SEI CERT Oracle Coding Standard for Java, aturan OBJ01-J (Limit accessibility of fields) | Standar pengkodean aman dari SEI Carnegie Mellon | Membatasi akses field karena field yang dapat diakses bebas mengurangi perlindungan invarian class. Menyediakan pengecualian untuk field tanpa perilaku atau invarian, field pada class package-private atau nested class private, dan konstanta statis immutable |

**Posisi R1 terhadap sumber.** R1 menerapkan ketentuan yang lebih ketat dibandingkan ketiga sumber. Sumber-sumber tersebut menganjurkan pembatasan akses field dan menghindari penggunaan `public` tanpa alasan yang kuat, tetapi masih memberikan beberapa pengecualian. R1 menetapkan bahwa seluruh atribut dalam DSL harus menggunakan modifier `private`, tanpa membedakan jenis class atau tujuan atribut. Pengetatan ini didasarkan pada empat pertimbangan.

1. DSL tidak mengenal `static` dan `final` sehingga pengecualian untuk konstanta tidak berlaku.
2. DSL memeriksa class yang memiliki constructor dan method sehingga pengecualian class tanpa perilaku bukan kasus utama.
3. Rule yang tegas dapat diperiksa tanpa konteks tambahan.
4. Tujuan pembelajaran DSL ini mencakup penerapan encapsulation secara konsisten.

Konsekuensi dari keputusan tersebut adalah class yang sebenarnya sah menurut Java, tetapi menggunakan field `public` karena alasan tertentu, tetap dilaporkan melanggar R1. Batasan ini dicatat pada Bagian 6.5. Atribut yang tidak memiliki modifier juga diperlakukan sebagai pelanggaran sehingga penerapan R1 lebih ketat daripada CERT yang masih menerima akses package-private pada kondisi tertentu.

Sumber yang digunakan dapat diakses melalui tautan berikut.

- https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html
- https://www.oracle.com/java/technologies/javase/codeconventions-programmingpractices.html
- https://wiki.sei.cmu.edu/confluence/spaces/java/pages/88487726/OBJ01-J.+Limit+accessibility+of+fields

### 3.5 Acuan 3 Google Java Style Guide sebagai Pendukung

Google Java Style Guide digunakan sebagai acuan pendukung untuk menetapkan sejumlah batas bahasa DSL. Panduan ini memiliki bagian bernomor, memuat aturan eksplisit yang menurut dokumennya dapat ditegakkan oleh manusia maupun alat, relevan dengan praktik penulisan Java, dan tersedia dalam versi daring yang dipelihara. Perannya terbatas pada keputusan perancangan dan tidak mencakup penyusunan rule validasi.

| Bagian | Ketentuan yang Dipakai | Dipakai pada |
|---|---|---|
| 2.2 File encoding | Berkas sumber berpengodean UTF-8 | Ketentuan leksikal (Bagian 4.10) |
| 5.1 Rules common to all identifiers | Identifier memakai huruf dan angka ASCII dengan underscore pada sedikit kasus tertentu | Ketentuan leksikal (Bagian 4.10) dan KP11 |
| 3.4.1 Exactly one top-level class declaration | Setiap top-level class berada pada berkasnya sendiri | KP2 |
| 4.8.2.1 One variable per declaration | Satu variabel per deklarasi | Bagian 2.4 |
| 4.8.7 Modifiers | Modifier ditulis dalam urutan tertentu | KP10 |

Sumber yang digunakan dapat diakses melalui tautan berikut.

- https://google.github.io/styleguide/javaguide.html

### 3.6 Alternatif Acuan yang Dipertimbangkan

| Alternatif | Status | Alasan Tidak Dipilih sebagai Acuan Utama | Pemanfaatan pada Dokumen |
|---|---|---|---|
| Oracle (Sun) Code Conventions 1999 | Arsip. Halaman Oracle menyatakan tidak dipelihara dan informasinya mungkin tidak lagi valid | Tidak memenuhi A5 dan disusun sebelum fitur Java modern | Bagian 10.1 dipakai sebagai pendukung R1 |
| SEI CERT Oracle Coding Standard for Java | Standar pengkodean aman | Berorientasi keamanan dan bukan spesifikasi struktur class | OBJ01-J dipakai sebagai pendukung R1 |
| Konfigurasi Checkstyle (`google_checks.xml`, `sun_checks.xml`) | Konfigurasi alat | Merupakan implementasi dari acuan. Dokumen acuan yang ditirunya menjadi sumber yang dirujuk | Tidak dijadikan acuan langsung karena merupakan konfigurasi alat, bukan dokumen sumber |
| JLS saja | Spesifikasi resmi | Ketentuan wajib tersedia tetapi JLS tidak menetapkan visibilitas atribut sebagai kewajiban | Dipakai sebagai acuan utama rule wajib |
| Google Java Style Guide saja | Panduan gaya | Tidak mendefinisikan keabsahan struktur, misalnya duplikasi dan nama constructor | Dipakai sebagai pendukung keputusan perancangan |

### 3.7 Acuan Teknis

Lark digunakan sebagai pustaka teknis untuk mendefinisikan grammar dan menjalankan parsing. Dokumentasinya menyatakan bahwa parser Earley dapat menangani seluruh grammar bebas konteks termasuk grammar yang ambigu, serta menyediakan pilihan parser lain berupa LALR(1). Dokumentasi paket Lark juga menyebutkan bahwa sejak versi 1.2, pustaka ini mendukung Python 3.8 ke atas. Informasi tersebut menjadi dasar pertimbangan teknis dalam pemilihan parser pada keputusan KP6. Lark tidak digunakan sebagai sumber rule validasi karena rule tetap mengacu pada JLS dan prinsip encapsulation.

Sumber yang digunakan dapat diakses melalui tautan berikut.

- https://pypi.org/project/lark
- https://lark-parser.readthedocs.io/

### 3.8 Matriks Keterlacakan Acuan ke Grammar dan Rule

Setiap ketentuan acuan dihubungkan dengan bagian rancangan yang menerapkannya. Matriks berikut menunjukkan wujud ketentuan tersebut pada produksi grammar, rule validasi, atau keputusan perancangan. Pemetaan ini memperjelas asal setiap pemeriksaan dan menunjukkan bagaimana acuan yang sama dapat mendasari lebih dari satu komponen DSL.

| Acuan dan Bagian | Ketentuan | Wujud pada Grammar | Wujud pada Rule atau Keputusan |
|---|---|---|---|
| JLS 3.8 dan 3.9 | Kata kunci tidak boleh menjadi identifier | Terminal `IDENT` (hanya empat reserved word) | R9, R10, KP13 |
| JLS 3.10.3 dan 3.10.8 | `true`, `false`, dan `null` tidak boleh menjadi identifier | Terminal `IDENT` | R9, R10 |
| JLS 6.6 | Arti akses `private` | Terminal `MODIFIER` pada `attribute` | R1 |
| JLS 8.1.1 | Modifier class dan modifier member berbeda | `CLASS_MODIFIER` dan `MODIFIER` (GD4) | KP10 |
| JLS 8.3 | Field ganda dan tipe field | Produksi `attribute` | R2, R3, R10 |
| JLS 8.8 | Nama constructor sama dengan class | Produksi `constructor` (GD1) | R4 |
| JLS 8.8.2 | Signature constructor | Produksi `constructor` | R5 |
| JLS 8.4 dan 8.4.2 | Signature method dan hasil method | Produksi `method` | R6, R10 |
| JLS 8.4.1 | Parameter ganda dan tipe parameter | Produksi `params` dan `param` | R7, R8, R10 |
| Oracle Java Tutorials, Code Conventions 10.1, CERT OBJ01-J | Pembatasan akses field | Terminal `MODIFIER` pada `attribute` | R1 |
| Google Java Style 2.2 | Pengodean UTF-8 | Tidak ada | Ketentuan leksikal (Bagian 4.10) |
| Google Java Style 5.1 | Identifier ASCII | Terminal `IDENT` | KP11 |
| Google Java Style 3.4.1 | Satu top-level class per berkas | Produksi `start` memuat satu class | KP2 |
| Google Java Style 4.8.2.1 | Satu variabel per deklarasi | Produksi `attribute` memuat satu nama | Bagian 2.4 |
| Google Java Style 4.8.7 | Urutan modifier | `MODIFIER` hanya satu per member | KP10 |

---

## 4. Rancangan DSL

Class Structure Validator mengadopsi sebagian bentuk sintaks deklarasi Java dan menerima satu deklarasi class dalam setiap berkas masukan. Bahasa yang diterima merupakan subset yang dibatasi pada class, atribut, constructor, method, dan parameter. Grammar DSL mendefinisikan bentuk deklarasi tersebut secara tersendiri, sedangkan pemrosesan memisahkan parsing dari semantic analysis agar bentuk penulisan dapat diperiksa sebelum rule diterapkan pada struktur yang terbentuk.

### 4.1 Karakteristik DSL

External DSL merupakan DSL yang memiliki grammar dan parser tersendiri di luar grammar bahasa yang digunakan untuk mengimplementasikan pemrosesnya. Dalam proyek ini, pengguna menulis masukan pada berkas `.dsl`, lalu Lark membaca masukan berdasarkan grammar yang didefinisikan dalam `grammar.lark`. Python digunakan untuk mengimplementasikan proses pembacaan, parsing, semantic analysis, dan pelaporan. Klasifikasi External DSL menjelaskan bagaimana bahasa didefinisikan dan diproses, bukan seberapa mirip sintaksnya dengan bahasa lain. Karena itu, penggunaan bentuk deklarasi Java tidak menjadikan berkas `.dsl` sebagai source code Java yang diproses oleh `javac`.

| Aspek | Keterangan | Alasan |
|---|---|---|
| Nama | Class Structure Validator | Menggambarkan fungsi yaitu memvalidasi struktur class |
| Ekstensi berkas | `.dsl` | Membedakan berkas masukan dari berkas Java sungguhan yang memuat elemen di luar ruang lingkup |
| Domain | Subset struktur deklarasi class Java pada pemrograman berorientasi objek | Sesuai topik penugasan |
| Jenis | External DSL | Masukan ditulis dalam berkas `.dsl` dan diproses menggunakan grammar serta parser tersendiri yang diimplementasikan dengan Python dan Lark |
| Sifat | Deklaratif | Pengguna menyatakan struktur class yang dimiliki dan cara pemeriksaan menjadi tanggung jawab program |
| Fungsi utama | Validasi | Hasil berupa penilaian terpenuhi atau dilanggar untuk setiap rule |
| Masukan | Berkas teks berisi satu deklarasi class | Lihat KP2 |
| Keluaran | Laporan teks pada terminal | Lihat KP12 |
| Bahasa implementasi | Python 3 dan Lark | Ditetapkan oleh ketentuan tugas |
| Pengguna sasaran | Mahasiswa dan pengembang pemula yang menyusun kerangka class | Lihat Bagian 4.2 |

### 4.2 Domain dan Pengguna Sasaran

**Domain.** Domain DSL mencakup struktur deklarasi class yang terdiri atas nama class, atribut, constructor, method, dan parameter. Fokus pemeriksaan berada pada bentuk deklarasi dan hubungan antar elemen tersebut. Isi pelaksanaan constructor maupun method tidak termasuk ke dalam domain karena DSL digunakan untuk memeriksa kerangka class sebelum logika program ditambahkan.

**Pengguna sasaran.** DSL ditujukan bagi mahasiswa dan pengembang pemula yang sedang menyusun kerangka class. Pada tahap tersebut, pengguna perlu mengetahui apakah deklarasi telah mengikuti struktur yang didukung dan memenuhi rule yang ditetapkan. Pemeriksaan ini membantu menemukan masalah struktural sejak awal tanpa menunggu seluruh kode program selesai ditulis.

| Kebutuhan Pengguna | Dukungan DSL |
|---|---|
| Mengetahui letak kesalahan penulisan | Laporan syntax error dengan baris, kolom, dan petunjuk |
| Mengetahui pelanggaran akses, duplikasi, ketidaksesuaian nama constructor, tipe yang tidak valid, dan kata kunci yang dipakai sebagai nama | Laporan hasil validasi per rule dengan nomor baris |
| Memastikan kerangka terbaca sesuai maksud | Ringkasan struktur yang terbaca |
| Memahami alasan sebuah ketentuan berlaku | Setiap rule memiliki acuan yang tercatat pada Bagian 6 |

### 4.3 Kebutuhan Rancangan

Kebutuhan rancangan diturunkan dari tujuan dan kebutuhan pengguna. Kebutuhan fungsional menetapkan kemampuan yang harus tersedia pada program, sedangkan kebutuhan non-fungsional menjelaskan kualitas penggunaan dan karakteristik teknis yang perlu dipenuhi agar DSL mudah dijalankan, ditelusuri, dan dikembangkan.

**Kebutuhan fungsional**

| Kode | Kebutuhan |
|---|---|
| KF1 | Program membaca satu berkas masukan yang berisi deklarasi class |
| KF2 | Program memeriksa kesesuaian teks dengan grammar dan melaporkan syntax error beserta lokasinya |
| KF3 | Program menampilkan ringkasan struktur class yang terbaca |
| KF4 | Program memeriksa seluruh rule dan melaporkan hasil setiap rule secara terpisah |
| KF5 | Program melaporkan setiap pelanggaran dengan nomor baris dan penjelasan |
| KF6 | Program menampilkan petunjuk penggunaan apabila dijalankan tanpa berkas masukan |

**Kebutuhan non-fungsional**

| Kode | Kebutuhan | Cara Pemenuhan |
|---|---|---|
| KN1 | Pesan mudah dipahami | Pesan berbahasa Indonesia, menyebut nama elemen, dan tidak memuat istilah internal parser |
| KN2 | Setiap rule dapat ditelusuri ke acuannya | Tabel rule mencantumkan acuan untuk setiap rule |
| KN3 | Rule baru mudah ditambahkan | Setiap rule berupa satu fungsi pemeriksaan dan satu entri pada daftar rule |
| KN4 | Dependensi minimal | Program hanya memerlukan pustaka Lark |
| KN5 | Dapat dijalankan pada berbagai sistem operasi | Skrip Python 3 yang tidak bergantung pada sistem operasi tertentu |

### 4.4 Prinsip Perancangan

Enam prinsip berikut menjadi pedoman ketika menetapkan bentuk bahasa, proses validasi, dan penyajian hasil. Prinsip tersebut menjaga agar kemiripan dengan Java tetap sejalan dengan kesederhanaan ruang lingkup, pemisahan tahap pemeriksaan, keterlacakan acuan, kejelasan laporan, dan kemudahan pengembangan.

| Prinsip | Penjelasan | Penerapan pada Rancangan |
|---|---|---|
| Penggunaan subset sintaks Java | Deklarasi mengikuti sebagian bentuk sintaks class, atribut, constructor, dan method pada Java | KP1 |
| Kesederhanaan | DSL hanya memuat elemen yang diperlukan untuk memeriksa struktur class | Ruang lingkup Bagian 2 |
| Pemisahan sintaks dan semantik | Grammar menentukan bentuk penulisan dan rule menentukan kebenaran struktur | KP4 |
| Keterlacakan | Setiap rule bersumber dari acuan yang dapat diperiksa | Bagian 3 dan 6 |
| Kejelasan laporan | Laporan menunjukkan lokasi, rule, dan penjelasan | KP8 dan Bagian 6.6 |
| Kemudahan perluasan | Rule dan elemen baru dapat ditambahkan tanpa mengubah rule lain | KP9 |

### 4.5 Model Konsep Domain

Model konsep domain menetapkan elemen yang dikenali DSL beserta hubungan di antaranya. Class menjadi wadah bagi atribut, constructor, dan method, sedangkan parameter menjadi bagian dari constructor atau method. Setiap konsep memiliki properti yang diperlukan untuk membentuk parse tree dan mendukung pemeriksaan rule. Model ini menjadi dasar penerjemahan konsep ke dalam produksi grammar pada Bagian 5.

#### 4.5.1 Konsep Utama

| Konsep | Properti | Hubungan |
|---|---|---|
| Class | Modifier (opsional), nama | Memiliki nol atau lebih atribut, constructor, dan method |
| Atribut | Modifier (opsional), tipe, nama, nomor baris | Dimiliki tepat satu class |
| Constructor | Modifier (opsional), nama, nomor baris | Dimiliki tepat satu class dan memiliki nol atau lebih parameter |
| Method | Modifier (opsional), return type, nama, nomor baris | Dimiliki tepat satu class dan memiliki nol atau lebih parameter |
| Parameter | Tipe, nama | Dimiliki tepat satu constructor atau method |

Nomor baris diperoleh secara otomatis dari posisi deklarasi pada teks masukan. Pengguna tidak perlu menuliskannya sebagai bagian dari sintaks DSL. Informasi tersebut disimpan oleh parser agar setiap pelanggaran yang ditemukan pada semantic analysis dapat dikaitkan dengan lokasi deklarasinya dan ditampilkan secara tepat dalam laporan.

#### 4.5.2 Konsep Turunan

| Konsep Turunan | Definisi | Dipakai oleh |
|---|---|---|
| Signature constructor | Urutan tipe parameter. Nama parameter dan modifier tidak termasuk | R5 |
| Signature method | Nama method dan urutan tipe parameter. Return type, nama parameter, dan modifier tidak termasuk | R6 |
| Kemunculan pertama | Deklarasi pertama dari nama atau signature yang muncul lebih dari satu kali | R2, R5, R6 |
| Kata kunci Java | Himpunan kata pada JLS 3.9 ditambah literal `true`, `false`, dan `null`. Daftar lengkap pada Bagian 6.4 | R9, R10 |

Definisi signature mengikuti JLS 8.4.2 untuk method dan JLS 8.8.2 untuk constructor. Java memiliki ketentuan signature yang lebih luas, tetapi DSL belum mendukung generic. Dalam batas fitur yang tersedia, dua signature dianggap override-equivalent apabila nama yang relevan dan urutan tipe parameternya sama persis. Penyederhanaan ini membuat pemeriksaan duplikasi konsisten dengan struktur yang dapat dinyatakan oleh grammar.

### 4.6 Kosakata Bahasa

Kosakata bahasa mencakup kata khusus dan simbol yang dapat muncul dalam deklarasi DSL. Unsur tersebut terdiri atas penanda deklarasi, modifier akses, pembatas blok, pemisah parameter, dan identifier yang digunakan sebagai nama atau tipe.

| Kategori | Anggota | Keterangan |
|---|---|---|
| Kata kunci | `class` | Menandai awal deklarasi class |
| Modifier class | `public` | Satu-satunya modifier yang diizinkan di depan class (JLS 8.1.1) |
| Modifier member | `public`, `private`, `protected` | Menentukan tingkat akses atribut, constructor, dan method |
| Pembuka dan penutup blok | `{` dan `}` | Membatasi isi class dan body constructor atau method |
| Pembuka dan penutup parameter | `(` dan `)` | Membatasi daftar parameter |
| Pemisah | `,` | Memisahkan parameter |
| Pengakhir | `;` | Mengakhiri deklarasi atribut |
| Identifier | Rangkaian huruf, angka, dan garis bawah | Nama class, tipe, atribut, method, dan parameter |

Kata `class`, `public`, `private`, dan `protected` adalah reserved word pada DSL ini dan tidak dapat dipakai sebagai identifier. Grammar menolaknya sebagai syntax error. Kata kunci Java lainnya diterima grammar sebagai identifier biasa dan ditolak pada semantic analysis oleh R9 atau R10 (lihat KP13). Nama tipe seperti `int`, `String`, dan `void` diperlakukan sebagai identifier biasa (lihat KP7).

### 4.7 Elemen Bahasa

Kosakata tersebut membentuk elemen bahasa dengan fungsi yang berbeda dalam deklarasi class. Class menjadi wadah bagi seluruh member, atribut menyimpan data, constructor menginisialisasi objek, dan method mendefinisikan perilaku. Parameter menjadi masukan bagi constructor atau method, sedangkan modifier dan identifier melengkapi deklarasi setiap elemen.

| Elemen | Peran | Komponen |
|---|---|---|
| Class | Wadah yang memuat seluruh member | Modifier class (opsional), nama, kumpulan member |
| Atribut | Menyimpan data milik objek | Modifier (opsional), tipe, nama |
| Constructor | Menginisialisasi objek | Modifier (opsional), nama, daftar parameter (opsional) |
| Method | Mendefinisikan perilaku objek | Modifier (opsional), return type, nama, daftar parameter (opsional) |
| Parameter | Masukan bagi constructor atau method | Tipe, nama |
| Modifier | Menentukan tingkat akses | `public`, `private`, atau `protected` |
| Identifier | Nama untuk class, tipe, atribut, method, dan parameter | Huruf, angka, dan garis bawah, diawali huruf atau garis bawah |

### 4.8 Bentuk Umum

Pola deklarasi berikut menunjukkan susunan umum setiap elemen sebelum dituliskan ke dalam grammar formal. Notasi `[ ... ]` menyatakan bagian opsional, `<...>` menunjukkan bagian yang harus diisi, dan `*` menandakan pengulangan nol kali atau lebih.

| Elemen | Bentuk Umum |
|---|---|
| Class | `[public] class <NamaClass> { <member>* }` |
| Atribut | `[<modifier>] <tipe> <nama> ;` |
| Constructor | `[<modifier>] <NamaClass> ( [<daftarParameter>] ) { }` |
| Method | `[<modifier>] <returnType> <nama> ( [<daftarParameter>] ) { }` |
| Daftar parameter | `<parameter> , <parameter> , ...` |
| Parameter | `<tipe> <nama>` |

### 4.9 Hierarki Struktur

Struktur class tersusun secara hierarkis. Class berada pada tingkat terluar dan memuat nol atau lebih member. Setiap member berupa atribut, constructor, atau method. Parameter menjadi bagian dari constructor atau method sehingga tidak berdiri sendiri di luar deklarasi tersebut.

```
class
├── modifier class (opsional)
├── nama class
└── member (nol atau lebih)
    ├── atribut
    │   ├── modifier (opsional)
    │   ├── tipe
    │   └── nama
    ├── constructor
    │   ├── modifier (opsional)
    │   ├── nama
    │   └── daftar parameter (opsional)
    │       └── parameter (satu atau lebih)
    │           ├── tipe
    │           └── nama
    └── method
        ├── modifier (opsional)
        ├── return type
        ├── nama
        └── daftar parameter (opsional)
            └── parameter (satu atau lebih)
                ├── tipe
                └── nama
```

### 4.10 Ketentuan Leksikal

Ketentuan leksikal menentukan bagaimana karakter dan rangkaian karakter dikenali sebelum struktur deklarasi dibentuk. Aturan ini mencakup pengodean berkas, perlakuan terhadap spasi, sensitivitas huruf besar dan kecil, bentuk identifier, serta kata-kata yang diperlakukan khusus oleh grammar atau semantic analysis.

| Aspek | Ketentuan | Alasan |
|---|---|---|
| Pengodean berkas | UTF-8 | Sejalan dengan Google Java Style Guide 2.2 |
| Spasi | Spasi, tab, dan baris baru diabaikan | Pengguna bebas mengatur tata letak. Pemeriksaan format berada di luar ruang lingkup |
| Huruf besar dan kecil | Sensitif. `Mahasiswa` dan `mahasiswa` adalah dua nama berbeda. Kata kunci hanya dikenali dalam huruf kecil | Java membedakan huruf besar dan kecil serta R2, R4, R9, dan R10 bergantung pada perbedaan ini (KP11) |
| Bentuk identifier | Diawali huruf atau garis bawah diikuti huruf, angka, atau garis bawah. Hanya karakter ASCII | Google Java Style Guide 5.1 (KP11) |
| Reserved word | `class`, `public`, `private`, `protected` ditolak grammar | Mencegah kata kunci struktur dibaca sebagai nama (KP13) |
| Kata kunci Java lainnya | Diterima grammar sebagai identifier dan ditolak oleh R9 atau R10 | KP13 |
| Komentar | Belum didukung | Lihat Bagian 2.4 |
| Jumlah class per berkas | Satu | Lihat KP2 |

### 4.11 Makna Elemen dan Kategori Pemeriksaan

Masukan DSL dinyatakan valid apabila memenuhi dua lapisan pemeriksaan. Parsing memastikan susunan token dan deklarasi sesuai dengan grammar sehingga parser dapat membentuk parse tree. Setelah itu, semantic analysis memeriksa makna struktur yang terbentuk terhadap seluruh rule yang ditetapkan. Pemisahan kedua tahap ini memungkinkan program membedakan kesalahan bentuk penulisan dari pelanggaran terhadap ketentuan struktur.

| Kategori | Hal yang Diperiksa | Rule |
|---|---|---|
| Akses | Perlindungan data melalui modifier atribut | R1 |
| Kesesuaian | Kewajaran tipe atribut dan tipe parameter serta keselarasan nama constructor dengan class | R3, R4, R8 |
| Duplikasi | Pengulangan nama atau signature dalam satu cakupan | R2, R5, R6, R7 |
| Identifier | Nama dan nama tipe tidak berupa kata kunci Java | R9, R10 |

### 4.12 Model Pemrosesan

Pemrosesan dimulai dari pembacaan berkas `.dsl` dan dilanjutkan dengan parsing berdasarkan grammar. Keberhasilan parsing menghasilkan parse tree yang digunakan untuk membentuk ringkasan struktur dan menjalankan semantic analysis. Apabila parsing gagal, program menampilkan syntax error dan menghentikan pemeriksaan lanjutan karena tidak tersedia parse tree yang dapat diperiksa.

```mermaid
flowchart LR
    A[Berkas .dsl] --> B[Pembacaan masukan]
    B --> C[Parsing berdasarkan grammar]
    C -->|tidak sesuai| D[Laporan syntax error]
    C -->|sesuai| E[Parse tree]
    E --> F[Ringkasan struktur]
    E --> G[Semantic analysis per rule]
    G --> H[Laporan hasil per rule]
```

| Tahap | Masukan | Proses | Keluaran |
|---|---|---|---|
| Pembacaan masukan | Path berkas dari argumen | Membaca isi berkas sebagai teks UTF-8 | Teks DSL |
| Parsing | Teks DSL dan grammar | Mencocokkan teks dengan grammar | Parse tree atau syntax error |
| Laporan syntax error | Informasi kesalahan dari parser | Menyusun lokasi, token yang ditemukan, token yang diharapkan, dan petunjuk | Laporan syntax error. Proses berhenti |
| Ringkasan struktur | Parse tree | Mengumpulkan class, atribut, constructor, dan method | Ringkasan struktur |
| Semantic analysis | Parse tree | Menjalankan pemeriksaan setiap rule | Daftar pelanggaran untuk setiap rule |
| Laporan hasil | Daftar pelanggaran | Menyusun status setiap rule dan ringkasan | Laporan hasil per rule |

Apabila parsing tidak berhasil, proses berhenti pada tahap pelaporan syntax error. Ringkasan struktur dan semantic analysis tidak dijalankan karena parser belum menghasilkan parse tree yang valid untuk dijadikan dasar pemeriksaan lebih lanjut. Ketika parsing berhasil, parse tree yang sama digunakan untuk membentuk ringkasan struktur dan menjalankan seluruh rule validasi.

### 4.13 Pemetaan Konsep Java ke DSL

DSL mengadopsi sebagian pola deklarasi Java sebagai dasar sintaks. Dukungan dibatasi pada fitur yang diperlukan untuk memeriksa kerangka class sehingga bahasa yang dihasilkan merupakan subset deklarasi Java, bukan implementasi seluruh bahasa Java. Pemetaan berikut menunjukkan konsep yang dapat direpresentasikan secara langsung, konsep yang hanya didukung sebagian, dan fitur yang belum tersedia.

| Konsep Java | Representasi pada DSL | Dukungan |
|---|---|---|
| Deklarasi class | `[public] class <Nama> { ... }` | Sebagian, hanya modifier `public` |
| Field | Atribut dengan modifier, tipe, dan nama | Sebagian, tanpa initial value dan satu variabel per deklarasi |
| Constructor | Constructor dengan body kosong | Sebagian, tanpa isi body |
| Method | Method dengan body kosong | Sebagian, tanpa isi body |
| Parameter | Pasangan tipe dan nama | Penuh untuk tipe sederhana |
| Modifier akses | `public`, `private`, `protected` | Penuh |
| Elemen lain (modifier tambahan, inheritance, generic, array, anotasi, `package`, `import`, class bersarang, komentar) | Tidak ada | Tidak didukung. Alasan pada Bagian 2.4 |

Penerimaan suatu deklarasi oleh DSL tidak berarti deklarasi tersebut otomatis menjadi program Java yang dapat dikompilasi. Sebagai contoh, `public String getNama() { }` dapat diterima oleh grammar DSL karena pemeriksaan difokuskan pada struktur deklarasi method. Dalam Java, method dengan return type `String` harus mengembalikan nilai sehingga body kosong pada contoh tersebut tidak memenuhi ketentuan kompilasi. Dengan demikian, validitas menurut DSL hanya menunjukkan kesesuaian masukan terhadap subset grammar dan rule yang ditetapkan, bukan kesesuaian terhadap seluruh ketentuan bahasa Java.

### 4.14 Keputusan Perancangan dan Alternatif

Keputusan perancangan berikut memengaruhi bentuk bahasa, proses validasi, atau kompleksitas implementasi. Setiap keputusan memuat dasar pertimbangan, alternatif yang dipertimbangkan, alasan alternatif tidak dipilih, serta konsekuensi dari pendekatan yang digunakan. Dengan demikian, batas kemampuan DSL dapat ditelusuri ke pertimbangan teknis yang mendasarinya.

**KP1 Mengadopsi subset sintaks deklarasi Java**

| Aspek | Penjelasan |
|---|---|
| Dasar | Topik dan acuan rule berasal dari Java. Pengguna sasaran sudah mengenal bentuk deklarasi Java sehingga penggunaan subset sintaks tersebut menjaga masukan tetap familier dan keterkaitan dengan acuan lebih langsung |
| Alternatif | (a) Sintaks khusus, misalnya `class Mahasiswa has attribute nama of String`. (b) Notasi diagram teks seperti UML berbasis teks |
| Alasan alternatif tidak dipilih | (a) Pengguna perlu mempelajari notasi baru dan keterkaitan dengan acuan menjadi kurang langsung. (b) Mewakili diagram sedangkan acuan berupa ketentuan atas deklarasi class |
| Konsekuensi | Kerangka class dapat ditulis dengan bentuk deklarasi yang familier bagi pengguna Java. Bahasa tetap dibatasi oleh grammar DSL sehingga fitur Java di luar ruang lingkup menimbulkan syntax error |

**KP2 Deklaratif dengan satu class per berkas**

| Aspek | Penjelasan |
|---|---|
| Dasar | Google Java Style Guide 3.4.1 menetapkan satu top-level class per berkas. Pemeriksaan satu class menyederhanakan grammar dan laporan |
| Alternatif | Beberapa class per berkas |
| Alasan alternatif tidak dipilih | Memerlukan rule tambahan seperti keunikan nama antarclass, memperbesar grammar, dan tidak diperlukan topik |
| Konsekuensi | Class bersarang dan beberapa class dalam satu berkas tidak didukung |

**KP3 Body constructor dan method dikosongkan**

| Aspek | Penjelasan |
|---|---|
| Dasar | Topik menyangkut struktur (kriteria S3 dan S5) |
| Alternatif | (a) Menerima isi body sebagai teks bebas hingga kurung kurawal seimbang. (b) Mengurai statement dan ekspresi lengkap |
| Alasan alternatif tidak dipilih | (a) Memerlukan penghitungan kurung bersarang tanpa menambah rule karena isi body tidak diperiksa. (b) Grammar menjadi jauh lebih besar dan memerlukan pemeriksaan tipe dan scope yang berada di luar topik |
| Konsekuensi | DSL dipakai untuk kerangka class dan tidak untuk kode lengkap |

**KP4 Pemeriksaan sintaks dan semantik dipisah**

| Aspek | Penjelasan |
|---|---|
| Dasar | Grammar bebas konteks tidak dapat membandingkan dua nama yang muncul di tempat berbeda, misalnya nama constructor dengan nama class atau nama atribut yang sama |
| Alternatif | (a) Memasukkan seluruh pemeriksaan ke dalam grammar. (b) Memeriksa rule saat parsing berlangsung melalui callback atau transformer |
| Alasan alternatif tidak dipilih | (a) Tidak mungkin untuk rule yang memerlukan perbandingan nama. (b) Mencampur sintaks dan semantik. Pelaporan seluruh pelanggaran sekaligus juga lebih mudah dilakukan pada parse tree yang sudah selesai terbentuk |
| Konsekuensi | Dua tahap pemeriksaan dengan semantic analysis hanya berjalan jika parsing berhasil |

**KP5 Rule mencakup ketentuan wajib dan prinsip desain tanpa konvensi penamaan**

| Aspek | Penjelasan |
|---|---|
| Dasar | Latar belakang (Bagian 1.2) membedakan pelanggaran ketentuan bahasa dan pelanggaran prinsip desain. Topik menyangkut keabsahan struktur class dan acuan tersedia untuk keduanya |
| Alternatif | (a) Hanya rule wajib dari JLS. (b) Menambahkan rule konvensi penamaan. (c) Hanya rule prinsip desain |
| Alasan alternatif tidak dipilih | (a) Hasilnya sama dengan compiler sehingga nilai tambahnya kecil, sedangkan R1 memberi pemeriksaan yang tidak dilakukan compiler. (b) Penamaan tidak mengubah keabsahan struktur dan tidak melibatkan hubungan antar elemen sehingga tidak memperlihatkan semantic analysis. (c) Tidak mencakup duplikasi dan kesesuaian nama constructor yang menjadi inti topik struktur |
| Konsekuensi | Dokumen mencatat jenis setiap rule (wajib dan prinsip desain) pada Bagian 6.3. Nama dengan huruf awal tidak lazim, misalnya class `mahasiswa`, tetap lolos selama berbentuk identifier yang sah dan bukan kata kunci |

**KP6 Parser Earley**

| Aspek | Penjelasan |
|---|---|
| Dasar | Dokumentasi Lark menyatakan Earley dapat mengurai semua grammar bebas konteks termasuk yang ambigu. Tiga jenis member berbagi awalan yang sama (modifier opsional lalu identifier) sehingga grammar dapat ditulis langsung tanpa penyusunan ulang |
| Alternatif | LALR(1) yang juga disediakan Lark |
| Alasan alternatif tidak dipilih | LALR(1) mungkin dapat dipakai untuk grammar ini tetapi belum diuji. Pada tahap perancangan Earley dipilih karena tidak memerlukan penyesuaian grammar terhadap batasan LALR(1). Ukuran masukan kecil sehingga perbedaan kecepatan tidak relevan |
| Konsekuensi | Dengan Earley laporan kesalahan menunjuk karakter dan bukan token sehingga kolom `Ditemukan` berisi satu karakter. LALR(1) dengan lexer kontekstual berpotensi menghasilkan pesan berbasis token yang lebih jelas dan dicatat sebagai pengembangan lanjutan |

**KP7 Tipe diperlakukan sebagai identifier biasa**

| Aspek | Penjelasan |
|---|---|
| Dasar | Pemeriksaan ketersediaan tipe berada di luar ruang lingkup (S3, S5) |
| Alternatif | Daftar tipe tetap, misalnya `int`, `double`, `boolean`, `String`, `void` |
| Alasan alternatif tidak dipilih | Class dengan tipe buatan sendiri seperti `Mahasiswa` akan ditolak. Daftar tetap memerlukan pembaruan dan pelacakan class lain |
| Konsekuensi | `void` pada atribut lolos parsing dan ditolak R3, pada parameter ditolak R8, dan kata kunci non-tipe pada posisi tipe ditolak R10 |

**KP8 Hasil validasi dilaporkan per rule**

| Aspek | Penjelasan |
|---|---|
| Dasar | Tujuan T4 dan prinsip kejelasan laporan. Pengguna perlu mengetahui rule yang lolos dan rule yang dilanggar |
| Alternatif | (a) Daftar pelanggaran tunggal yang diurutkan menurut baris. (b) Berhenti pada pelanggaran pertama |
| Alasan alternatif tidak dipilih | (a) Tidak memperlihatkan rule yang sudah diperiksa dan lolos. (b) Memaksa pengguna memperbaiki dan menjalankan ulang berkali-kali |
| Konsekuensi | Laporan lebih panjang tetapi seluruh rule terlihat statusnya |

**KP9 Setiap rule berupa satu fungsi pada sebuah daftar**

| Aspek | Penjelasan |
|---|---|
| Dasar | Kebutuhan KN3 yaitu rule baru mudah ditambahkan |
| Alternatif | (a) Satu fungsi besar untuk seluruh pemeriksaan. (b) Satu class per rule. (c) Rule dalam berkas konfigurasi eksternal |
| Alasan alternatif tidak dipilih | (a) Sulit diuji per rule. (b) Berlebihan untuk sepuluh rule. (c) Menambah format yang harus dirancang tanpa kebutuhan nyata |
| Konsekuensi | Menambah atau melepas rule berarti menambah atau melepas satu fungsi dan satu entri daftar |

**KP10 Hanya `public` pada class dan satu modifier akses pada member**

| Aspek | Penjelasan |
|---|---|
| Dasar | JLS 8.1.1 membatasi `protected` dan `private` pada member class. Google Java Style Guide 4.8.7 mengatur urutan modifier sehingga banyak modifier menambah rule urutan |
| Alternatif | Mendukung banyak modifier seperti `static`, `final`, dan `abstract` |
| Alasan alternatif tidak dipilih | Menambah rule urutan modifier, konstanta, dan method abstract sehingga kriteria S5 tidak terpenuhi |
| Konsekuensi | Atribut konstanta (`static final`) tidak dapat dinyatakan |

**KP11 Identifier ASCII dan peka huruf besar kecil**

| Aspek | Penjelasan |
|---|---|
| Dasar | Java membedakan huruf besar dan kecil. Google Java Style Guide 5.1 membatasi identifier pada huruf dan angka ASCII |
| Alternatif | (a) Mendukung huruf Unicode. (b) Tidak peka huruf besar kecil |
| Alasan alternatif tidak dipilih | (a) Memperumit pola identifier dan menyimpang dari Google Java Style Guide 5.1. (b) `Mahasiswa` dan `mahasiswa` dianggap sama sehingga R4 tidak dapat membedakan nama constructor yang salah huruf besar |
| Konsekuensi | Nama berhuruf non-ASCII ditolak sebagai syntax error |

**KP12 Antarmuka baris perintah dengan laporan teks berbahasa Indonesia**

| Aspek | Penjelasan |
|---|---|
| Dasar | Pengguna sasaran adalah mahasiswa Indonesia (KN1) dan ketentuan tugas tidak menuntut antarmuka grafis |
| Alternatif | (a) Laporan berbahasa Inggris. (b) Antarmuka grafis atau web |
| Alasan alternatif tidak dipilih | (a) Pesan kurang mudah dipahami oleh pengguna sasaran. (b) Menambah pekerjaan antarmuka tanpa menambah nilai pemeriksaan |
| Konsekuensi | Istilah Java seperti `private`, `constructor`, dan `method` tetap ditulis dalam bahasa aslinya |

**KP13 Kata kunci Java diperiksa pada semantic analysis dan hanya empat reserved word yang ditolak grammar**

| Aspek | Penjelasan |
|---|---|
| Dasar | Tipe primitif dan `void` sah pada posisi tipe tetapi tidak pada posisi nama, sedangkan grammar memakai satu terminal `IDENT` untuk keduanya. Empat reserved word tetap ditolak grammar karena `class` dan modifier menandai awal deklarasi dan perlu dibedakan dari identifier (GD4) |
| Alternatif | (a) Memasukkan seluruh kata kunci Java ke negative lookahead pada `IDENT`. (b) Memisahkan terminal nama dan terminal tipe pada grammar. (c) Hanya menolak empat reserved word dan tidak memeriksa kata kunci lain |
| Alasan alternatif tidak dipilih | (a) Tipe primitif ikut ditolak sehingga `int` tidak dapat menjadi tipe. (b) Grammar bertambah dan pelanggaran hanya dilaporkan sebagai syntax error umum tanpa penjelasan spesifik. (c) DSL menerima nama yang ditolak compiler sehingga validasi tidak lengkap |
| Konsekuensi | Empat reserved word dilaporkan sebagai syntax error dan kata kunci lain sebagai pelanggaran R9 atau R10. Perbedaan perlakuan ini dicatat pada Bagian 4.15 |

### 4.15 Batasan Rancangan

Batasan berikut merupakan konsekuensi dari ruang lingkup dan keputusan teknis yang telah ditetapkan. Pencatatannya membedakan fitur yang memang tidak diperiksa dari keterbatasan yang muncul akibat karakteristik parser dan strategi pelaporan.

| No | Batasan | Jenis | Dampak |
|---|---|---|---|
| 1 | Kebenaran logika isi constructor dan method tidak diperiksa | Pilihan ruang lingkup | DSL tidak menggantikan compiler |
| 2 | Ketersediaan tipe pada pustaka Java tidak diperiksa | Pilihan ruang lingkup | Tipe yang tidak ada tetap lolos |
| 3 | Satu class per berkas tanpa class bersarang | Pilihan ruang lingkup | Berkas dengan beberapa class dilaporkan sebagai syntax error |
| 4 | Komentar belum didukung | Pilihan ruang lingkup | Teks komentar dilaporkan sebagai syntax error |
| 5 | Elemen di luar ruang lingkup dilaporkan sebagai syntax error umum | Sifat rancangan | Laporan tidak membedakan salah tulis dan elemen yang belum didukung |
| 6 | Syntax error menunjuk token pertama yang tidak dapat diterima yang dapat berada setelah letak kesalahan sebenarnya | Sifat parser | Misalnya titik koma yang hilang terdeteksi pada baris berikutnya |
| 7 | Konvensi penamaan tidak diperiksa | Pilihan ruang lingkup | Nama dengan huruf awal tidak lazim tetap lolos selama berbentuk identifier yang sah dan bukan kata kunci |
| 8 | Kata kunci kontekstual (misalnya `var` dan `record`) tidak diperiksa | Pilihan ruang lingkup | Nama tersebut tetap lolos |
| 9 | Empat reserved word dilaporkan sebagai syntax error sedangkan kata kunci lain dilaporkan sebagai pelanggaran rule | Sifat rancangan (KP13) | Pelaporan berbeda untuk dua kelompok kata kunci |

---

## 5. Rancangan Grammar

Grammar merupakan representasi formal dari rancangan konseptual pada Bagian 4. Elemen bahasa, bentuk umum deklarasi, dan ketentuan leksikal diterjemahkan menjadi aturan produksi serta terminal yang dapat diproses oleh parser. Dengan demikian, konsep dan batas bahasa yang telah ditetapkan memiliki bentuk formal yang dapat digunakan untuk mengenali masukan DSL.

### 5.1 Alat dan Notasi

Grammar ditulis menggunakan notasi EBNF yang didukung oleh pustaka Lark dan disimpan dalam berkas `grammar.lark`. Parser menggunakan algoritma Earley sesuai pertimbangan teknis pada KP6. Notasi EBNF membedakan bagian wajib, bagian opsional, pilihan, dan pengulangan sehingga susunan deklarasi dapat dinyatakan secara ringkas.

| Notasi | Arti |
|---|---|
| `[ ... ]` | Bagian opsional |
| `( ... )*` | Bagian dalam kurung diulang nol kali atau lebih |
| `elemen*` | Elemen diulang nol kali atau lebih |
| `\|` | Pilihan |
| `"teks"` | Teks harus muncul persis seperti tertulis |
| `/pola/` | Pola ekspresi reguler |

### 5.2 Pemetaan Rancangan ke Produksi

Konsep dalam model domain memiliki representasi formal pada grammar. Class, atribut, constructor, method, parameter, modifier, dan identifier masing-masing diterjemahkan menjadi produksi atau terminal yang sesuai.

| Konsep pada Rancangan DSL | Produksi atau Terminal |
|---|---|
| Class | `start` |
| Modifier class | `CLASS_MODIFIER` |
| Member | `member` |
| Atribut | `attribute` |
| Constructor | `constructor` |
| Method | `method` |
| Daftar parameter | `params` |
| Parameter | `param` |
| Modifier member | `MODIFIER` |
| Identifier | `IDENT` |
| Spasi, tab, baris baru | `WS` (diabaikan) |

### 5.3 Grammar Lengkap

```
start: [CLASS_MODIFIER] "class" IDENT "{" member* "}"

?member: attribute | constructor | method

attribute: [MODIFIER] IDENT IDENT ";"
constructor: [MODIFIER] IDENT "(" [params] ")" "{" "}"
method: [MODIFIER] IDENT IDENT "(" [params] ")" "{" "}"

params: param ("," param)*
param: IDENT IDENT

CLASS_MODIFIER: "public"
MODIFIER: "public" | "private" | "protected"
IDENT: /(?!(public|private|protected|class)\b)[A-Za-z_][A-Za-z0-9_]*/

%import common.WS
%ignore WS
```

### 5.4 Penjelasan Produksi

Setiap produksi mengenali bentuk deklarasi tertentu. Penjelasan berikut menguraikan susunan elemen yang diterima oleh masing-masing produksi dan cara grammar membedakan atribut, constructor, method, serta daftar parameter.

| Produksi | Penjelasan |
|---|---|
| `start` | Titik awal grammar. Terdiri atas modifier class opsional, kata kunci `class`, nama class, tanda `{`, nol atau lebih member, dan tanda `}` |
| `member` | Isi class berupa atribut, constructor, atau method. Tanda `?` membuat node `member` tidak muncul pada parse tree sehingga pohon langsung memuat jenis member sebenarnya |
| `attribute` | Modifier opsional, dua identifier berturut-turut (tipe dan nama), lalu `;` |
| `constructor` | Modifier opsional, satu identifier (nama), daftar parameter opsional dalam kurung, dan body kosong `{ }` |
| `method` | Modifier opsional, dua identifier (return type dan nama), daftar parameter opsional dalam kurung, dan body kosong `{ }` |
| `params` | Satu atau lebih parameter dipisahkan koma |
| `param` | Dua identifier berturut-turut (tipe dan nama) |

### 5.5 Penjelasan Terminal

Terminal merupakan unsur leksikal yang dikenali parser ketika membaca masukan. `CLASS_MODIFIER` dan `MODIFIER` membedakan modifier pada class dan member, sedangkan `IDENT` mengenali nama serta tipe. Terminal `WS` mengatur perlakuan terhadap spasi, tab, dan baris baru sesuai ketentuan leksikal.

| Terminal | Penjelasan |
|---|---|
| `CLASS_MODIFIER` | Modifier di depan class yaitu `public`. `private` dan `protected` tidak diizinkan pada class paling luar (JLS 8.1.1) |
| `MODIFIER` | Salah satu dari `public`, `private`, atau `protected` dan dipakai pada member |
| `IDENT` | Rangkaian huruf, angka, dan garis bawah yang diawali huruf atau garis bawah. Pola memuat pengecualian negatif (negative lookahead) sehingga empat reserved word tidak terbaca sebagai identifier. Kata kunci Java lainnya diterima dan diperiksa oleh R9 dan R10 (KP13) |
| `WS` | Spasi, tab, dan baris baru. Diabaikan oleh parser |

### 5.6 Keputusan Perancangan Grammar

Penyusunan grammar memerlukan beberapa keputusan agar bentuk bahasa tetap sederhana dan dapat diproses oleh parser yang dipilih. Setiap keputusan menjelaskan alasan suatu pola digunakan, batasan yang dipertimbangkan, dan dampaknya terhadap parse tree maupun tahap validasi berikutnya.

| Kode | Keputusan | Dasar | Alternatif dan Alasan Tidak Dipilih |
|---|---|---|---|
| GD1 | Constructor dibedakan dari method berdasarkan jumlah identifier sebelum kurung buka | Constructor tidak memiliki return type | Kata kunci khusus `constructor` menyimpang dari sintaks Java (KP1). Membandingkan nama dengan class pada grammar tidak mungkin (KP4) |
| GD2 | Atribut dibedakan dari method oleh tanda penutup (`;` atau kurung) | Kedua bentuk sama-sama diawali modifier opsional dan dua identifier | Tidak ada alternatif yang lebih sederhana tanpa mengubah sintaks Java |
| GD3 | `void` diterima sebagai identifier pada posisi tipe atribut dan tipe parameter | KP7 yaitu tipe diperlakukan sebagai identifier. Pada return type `void` memang sah | Menolak `void` di grammar memerlukan pembeda posisi tipe dan pesan kesalahan menjadi syntax error umum. Dengan R3 dan R8 pesannya spesifik |
| GD4 | `CLASS_MODIFIER` terpisah dari `MODIFIER` | JLS 8.1.1 membedakan modifier class paling luar dan modifier member | Memakai satu terminal membuat `private class` diterima grammar |
| GD5 | Pengulangan memakai `*` | Struktur bersifat datar | Produksi rekursif yang ditulis manual tidak menambah kemampuan dan lebih sulit dibaca |
| GD6 | Node `member` disembunyikan dengan `?` | Parse tree lebih ringkas | Mempertahankan node `member` menambah satu tingkat tanpa informasi baru |

### 5.7 Keterbatasan Grammar

Grammar dibatasi pada fitur yang telah ditetapkan dalam ruang lingkup DSL. Generic, array, modifier tambahan, lebih dari satu modifier pada setiap member, inheritance, interface, anotasi, class bersarang, komentar, initial value atribut, dan isi body constructor maupun method belum didukung. Pembatasan ini mengikuti alasan ruang lingkup pada Bagian 2.4 serta batasan rancangan pada Bagian 4.15.

### 5.8 Contoh Penerapan Grammar

Contoh berikut menggunakan bentuk utama yang didukung grammar, meliputi modifier class, beberapa atribut, constructor dengan parameter, serta method dengan dan tanpa parameter. Setiap deklarasi dapat dihubungkan dengan produksi grammar yang mengenali susunannya.

```
public class Mahasiswa {
    private String nama;
    private int umur;

    Mahasiswa(String nama, int umur) { }

    public String getNama() { }
    public void setNama(String nama) { }
}
```

| Bagian Program | Produksi | Penjelasan |
|---|---|---|
| `public class Mahasiswa {` | `start` | `public` sebagai `CLASS_MODIFIER`, kata kunci `class`, nama class, dan `{` |
| `private String nama;` | `attribute` | Modifier `private`, tipe `String`, nama `nama`, diakhiri `;` |
| `private int umur;` | `attribute` | Modifier `private`, tipe `int`, nama `umur`, diakhiri `;` |
| `Mahasiswa(String nama, int umur) { }` | `constructor` dengan `params` | Satu identifier sebagai nama, dua `param` dipisah koma, body kosong |
| `public String getNama() { }` | `method` | Modifier `public`, return type `String`, nama `getNama`, tanpa parameter |
| `public void setNama(String nama) { }` | `method` dengan `params` | Modifier `public`, return type `void`, nama `setNama`, satu `param` |
| `}` | `start` | Penutup class |

Contoh tersebut sesuai dengan grammar karena seluruh deklarasi mengikuti bentuk yang telah ditetapkan. Struktur yang terbentuk juga tidak melanggar sepuluh rule validasi pada Bagian 6 sehingga dapat digunakan sebagai acuan masukan yang valid.

---

## 6. Rules Validasi

### 6.1 Dasar Penyusunan Rule

Sepuluh rule disusun berdasarkan lima pertimbangan agar pemeriksaan tetap relevan dengan tujuan dan dapat diselesaikan secara menyeluruh. Setiap rule harus memiliki dasar yang dapat ditelusuri pada acuan di Bagian 3 (A1 dan A2), dapat diperiksa dari struktur deklarasi tanpa mengurai isi body constructor atau method (S3), serta berkaitan dengan atribut, constructor, method, parameter, atau identifier pada posisi nama dan posisi tipe (S1). Class juga digunakan sebagai pembanding ketika nama constructor diperiksa. Selain itu, rule perlu mencakup ketentuan wajib dari JLS dan prinsip desain encapsulation (KP5). Jumlah rule dibatasi agar setiap pemeriksaan dapat didokumentasikan dan diuji secara penuh dalam waktu pengerjaan tugas (S5).

Sebaran rule berdasarkan objek dalam struktur class ditunjukkan pada tabel berikut.

| Objek | Rule |
|---|---|
| Class | Tidak ada rule langsung. Nama class menjadi pembanding R4 dan diperiksa oleh R9 |
| Atribut | R1, R2, R3 |
| Constructor | R4, R5 |
| Method | R6 |
| Parameter | R7, R8 |
| Identifier pada posisi nama dan posisi tipe | R9, R10 |

Jumlah sepuluh rule merupakan hasil seleksi berdasarkan ruang lingkup yang ditetapkan dan bukan batas maksimal kemampuan DSL. Rule tambahan dapat dikembangkan apabila terdapat kebutuhan serta acuan yang relevan.

### 6.2 Tahap Pemeriksaan

Pemeriksaan terdiri atas dua tahap yang memiliki tanggung jawab berbeda.

1. **Parsing.** Parser mencocokkan teks masukan dengan grammar untuk memastikan susunan deklarasi sesuai dengan bentuk bahasa yang didukung. Apabila ditemukan bagian yang tidak sesuai, program menampilkan syntax error beserta posisi dan petunjuk perbaikan apabila tersedia.
2. **Semantic analysis.** Tahap ini dijalankan setelah parsing berhasil menghasilkan parse tree. Setiap rule memeriksa aspek struktur yang menjadi tanggung jawabnya. Pelanggaran pada satu rule tidak menghentikan pemeriksaan rule lainnya sehingga seluruh temuan dapat dilaporkan dalam satu kali eksekusi (KP8).

### 6.3 Daftar Rule

Sepuluh rule berikut merupakan hasil seleksi berdasarkan kriteria pada Bagian 6.1. Daftar ini merangkum objek, kategori, jenis pelanggaran, dan acuan untuk setiap pemeriksaan. Rincian kondisi pelanggaran, contoh, pesan, serta batas pemeriksaan dijelaskan pada Bagian 6.5.

| Rule | Isi | Objek | Kategori | Jenis | Acuan |
|---|---|---|---|---|---|
| R1 | Atribut harus private | Atribut | Akses | Prinsip desain | Oracle Java Tutorials, Oracle Code Conventions 10.1, SEI CERT OBJ01-J, dan JLS 6.6 untuk arti `private` |
| R2 | Atribut tidak boleh duplikat | Atribut | Duplikasi | Wajib (compile-time error) | JLS 8.3 |
| R3 | Tipe atribut tidak boleh void | Atribut | Kesesuaian | Wajib (compile-time error) | JLS 8.3 |
| R4 | Nama constructor harus sama dengan nama class | Constructor | Kesesuaian | Wajib (compile-time error) | JLS 8.8 |
| R5 | Constructor tidak boleh memiliki signature yang sama | Constructor | Duplikasi | Wajib (compile-time error) | JLS 8.8.2 dan 8.4.2 |
| R6 | Method tidak boleh memiliki signature yang sama | Method | Duplikasi | Wajib (compile-time error) | JLS 8.4 dan 8.4.2 |
| R7 | Nama parameter tidak boleh duplikat dalam satu daftar parameter | Parameter | Duplikasi | Wajib (compile-time error) | JLS 8.4.1 |
| R8 | Tipe parameter tidak boleh void | Parameter | Kesesuaian | Wajib (compile-time error) | JLS 8.4.1 |
| R9 | Nama class, atribut, method, dan parameter tidak boleh berupa kata kunci Java | Class, atribut, method, parameter (posisi nama) | Identifier | Wajib (compile-time error) | JLS 3.8, 3.9, 3.10.3, 3.10.8 |
| R10 | Nama tipe tidak boleh berupa kata kunci Java selain tipe primitif dan void | Atribut, method, parameter (posisi tipe) | Identifier | Wajib (compile-time error) | JLS 3.8, 3.9, 8.3, 8.4.1 |

Kolom jenis membedakan dua dasar pemeriksaan. Rule berjenis wajib berasal dari ketentuan JLS yang menyatakan pelanggarannya sebagai compile-time error. Rule berjenis prinsip desain didasarkan pada penerapan encapsulation dan bukan kewajiban yang dipaksakan oleh bahasa Java. Pembedaan ini mencegah seluruh pelanggaran DSL dianggap sebagai kesalahan yang pasti ditolak compiler.

### 6.4 Definisi dan Istilah

Beberapa istilah digunakan secara khusus dalam semantic analysis, terutama untuk membentuk signature, menentukan deklarasi duplikat, membedakan posisi nama dan tipe, serta mengelompokkan kata kunci Java. Definisi berikut menjadi dasar yang digunakan secara konsisten oleh seluruh rule.

| Istilah | Definisi |
|---|---|
| Signature constructor | Urutan tipe parameter |
| Signature method | Nama method dan urutan tipe parameter |
| Kemunculan pertama | Deklarasi paling awal dari sebuah nama atau signature. Deklarasi berikutnya dilaporkan sebagai pelanggaran dan menyebut baris kemunculan pertama |
| Peka huruf besar kecil | Dua nama dianggap sama hanya apabila setiap karakternya identik termasuk huruf besar dan kecil |
| Posisi nama | Nama class, nama atribut, nama method, dan nama parameter. Nama constructor tidak termasuk karena sudah dicakup R4 |
| Posisi tipe | Tipe atribut, tipe parameter, dan return type method |
| Tipe primitif | `boolean`, `byte`, `short`, `int`, `long`, `char`, `float`, `double` |
| Kata kunci non-tipe | `abstract`, `assert`, `break`, `case`, `catch`, `class`, `const`, `continue`, `default`, `do`, `else`, `enum`, `extends`, `final`, `finally`, `for`, `goto`, `if`, `implements`, `import`, `instanceof`, `interface`, `native`, `new`, `package`, `private`, `protected`, `public`, `return`, `static`, `strictfp`, `super`, `switch`, `synchronized`, `this`, `throw`, `throws`, `transient`, `try`, `volatile`, `while`, `_`, serta literal `true`, `false`, dan `null`. Empat di antaranya (`class`, `public`, `private`, `protected`) sudah ditolak grammar |
| Kata kunci Java | Gabungan kata kunci non-tipe, tipe primitif, dan `void` |

Perlakuan kata kunci ditentukan oleh posisi kemunculannya. Pada posisi nama, seluruh kata kunci Java ditolak oleh R9. Pada posisi tipe, R10 hanya menolak kata kunci non-tipe, sedangkan tipe primitif tetap diperbolehkan. `void` sah sebagai return type method, tetapi penggunaannya pada tipe atribut dan tipe parameter dilaporkan oleh R3 dan R8. Pemisahan tanggung jawab ini mencegah satu pelanggaran menghasilkan laporan ganda.

### 6.5 Rincian Rule

Setiap rule dijabarkan berdasarkan objek yang diperiksa, acuan, kondisi pelanggaran, contoh, pesan, alasan penyertaan, dan batas pemeriksaan. Susunan yang seragam memudahkan perbandingan antar-rule dan memperlihatkan perbedaan antara ketentuan wajib JLS dengan prinsip encapsulation pada R1.

**R1 Atribut harus private**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa data class terlindungi dari akses langsung di luar class |
| Objek, kategori, jenis | Atribut, Akses, Prinsip desain |
| Acuan | Oracle Java Tutorials (Controlling Access), Oracle Code Conventions 10.1, SEI CERT OBJ01-J, dan JLS 6.6 untuk arti `private` |
| Dasar ketentuan | Ketiga sumber menganjurkan membatasi akses field dan menghindari field `public` tanpa alasan yang baik. JLS 6.6 menjelaskan bahwa member `private` hanya dapat diakses di dalam body top-level class yang memuatnya |
| Dilanggar jika | Atribut memakai `public` atau `protected`, atau tidak memakai modifier |
| Contoh melanggar | `public String judul;` |
| Contoh sesuai | `private String judul;` |
| Pesan | `Atribut 'judul' tidak private.` |
| Alasan dimasukkan | Merupakan penerapan encapsulation yang menjadi inti desain class dan satu-satunya rule yang memeriksa hal di luar jangkauan compiler |
| Batasan | Lebih ketat daripada sumber (Bagian 3.4). Pengecualian field tanpa perilaku dan konstanta tidak diterapkan |

**R2 Atribut tidak boleh duplikat**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa satu nama atribut hanya dideklarasikan sekali dalam satu class |
| Objek, kategori, jenis | Atribut, Duplikasi, Wajib |
| Acuan | JLS 8.3 |
| Dasar ketentuan | Dua field dengan nama sama dalam satu class adalah compile-time error |
| Dilanggar jika | Nama atribut sama persis (peka huruf besar kecil) muncul lebih dari sekali. Tipe dan modifier tidak diperhitungkan |
| Contoh melanggar | `private int tahun;` lalu `private int tahun;` |
| Contoh sesuai | `private int tahun;` lalu `private int bulan;` |
| Pesan | `Atribut 'tahun' sudah dideklarasikan di baris 3.` |
| Alasan dimasukkan | Merupakan kesalahan yang menghentikan kompilasi dan mudah terjadi pada class dengan banyak atribut |
| Batasan | Setiap kemunculan berikutnya dilaporkan terpisah dengan menyebut kemunculan pertama |

**R3 Tipe atribut tidak boleh void**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa atribut memiliki tipe data yang dapat menyimpan nilai |
| Objek, kategori, jenis | Atribut, Kesesuaian, Wajib |
| Acuan | JLS 8.3 |
| Dasar ketentuan | Tipe field adalah tipe primitif atau reference. `void` tidak termasuk |
| Dilanggar jika | Tipe atribut adalah `void` |
| Contoh melanggar | `private void data;` |
| Contoh sesuai | `private int data;` |
| Pesan | `Tipe atribut 'data' adalah void.` |
| Alasan dimasukkan | Grammar menerima `void` sebagai identifier biasa (GD3) sehingga rule ini diperlukan untuk menolaknya |
| Batasan | Hanya memeriksa `void`. Kata kunci lain pada posisi tipe diperiksa R10 dan ketersediaan tipe lain tidak diperiksa |

**R4 Nama constructor harus sama dengan nama class**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa constructor ditulis dengan nama yang sama persis dengan class pemiliknya |
| Objek, kategori, jenis | Constructor, Kesesuaian, Wajib |
| Acuan | JLS 8.8 |
| Dasar ketentuan | Nama pada deklarator constructor harus sama dengan nama sederhana class yang memuatnya. Jika tidak terjadi compile-time error |
| Dilanggar jika | Nama constructor berbeda dari nama class termasuk perbedaan huruf besar dan kecil |
| Contoh melanggar | Pada `class Mobil` terdapat `Motor(String merk) { }` |
| Contoh sesuai | `Mobil(String merk) { }` |
| Pesan | `Constructor 'Motor' tidak sama dengan nama class 'Mobil'.` |
| Alasan dimasukkan | Memerlukan perbandingan antar elemen sehingga tidak dapat dilakukan grammar (KP4) |
| Batasan | Elemen berbentuk satu identifier diikuti kurung selalu dibaca sebagai constructor. Method yang lupa menuliskan return type dilaporkan sebagai constructor bernama salah |

**R5 Constructor tidak boleh memiliki signature yang sama**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa dua constructor dalam satu class dapat dibedakan dari urutan tipe parameternya |
| Objek, kategori, jenis | Constructor, Duplikasi, Wajib |
| Acuan | JLS 8.8.2 dan 8.4.2 |
| Dasar ketentuan | Mendeklarasikan dua constructor dengan signature override-equivalent dalam satu class adalah compile-time error. Signature didefinisikan pada 8.4.2 |
| Dilanggar jika | Dua constructor memiliki urutan tipe parameter yang sama. Nama parameter dan modifier tidak diperhitungkan |
| Contoh melanggar | `Mobil(String merk) { }` dan `Mobil(String warna) { }` |
| Contoh sesuai | `Mobil(String merk) { }` dan `Mobil(String merk, int tahun) { }` |
| Pesan | `Constructor dengan parameter (String) sudah dideklarasikan di baris 5.` |
| Alasan dimasukkan | Overloading yang tidak dapat dibedakan menimbulkan ambiguitas pada pemanggilan |
| Batasan | Constructor yang melanggar R4 tidak diikutkan agar satu kesalahan tidak dilaporkan dua kali |

**R6 Method tidak boleh memiliki signature yang sama**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa dua method dalam satu class dapat dibedakan dari nama dan urutan tipe parameternya |
| Objek, kategori, jenis | Method, Duplikasi, Wajib |
| Acuan | JLS 8.4 dan 8.4.2 |
| Dasar ketentuan | Dua method dengan signature override-equivalent dalam satu class adalah compile-time error |
| Dilanggar jika | Dua method memiliki nama dan urutan tipe parameter yang sama. Return type, nama parameter, dan modifier tidak diperhitungkan |
| Contoh melanggar | `public double getSaldo() { }` dan `public double getSaldo() { }`. Pelanggaran juga terjadi bila return type berbeda, misalnya `public int getSaldo() { }` |
| Contoh sesuai | `public double getSaldo() { }` dan `public double getSaldo(int bulan) { }` (overloading) |
| Pesan | `Method 'getSaldo()' sudah dideklarasikan di baris 5.` |
| Alasan dimasukkan | Termasuk kesalahan struktur yang paling sering menghentikan kompilasi |
| Batasan | Setiap kemunculan berikutnya dilaporkan terpisah dengan menyebut kemunculan pertama |

**R7 Nama parameter tidak boleh duplikat**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa nama parameter dalam satu daftar parameter tidak berulang |
| Objek, kategori, jenis | Parameter, Duplikasi, Wajib |
| Acuan | JLS 8.4.1 (berlaku untuk constructor melalui 8.8.1) |
| Dasar ketentuan | Dua parameter dengan nama sama dalam satu deklarasi adalah compile-time error |
| Dilanggar jika | Dalam satu daftar parameter sebuah nama muncul lebih dari sekali. Daftar parameter berbeda diperiksa terpisah |
| Contoh melanggar | `public void setor(double jumlah, double jumlah) { }` |
| Contoh sesuai | `public void setor(double jumlah, double bunga) { }` |
| Pesan | `Parameter 'jumlah' duplikat pada method 'setor'.` Untuk constructor `Parameter 'jumlah' duplikat pada constructor 'Akun'.` |
| Alasan dimasukkan | Nama parameter yang sama membuat parameter tidak dapat dirujuk secara tegas |
| Batasan | Tipe parameter tidak diperhitungkan |

**R8 Tipe parameter tidak boleh void**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa parameter memiliki tipe data yang dapat menampung nilai |
| Objek, kategori, jenis | Parameter, Kesesuaian, Wajib |
| Acuan | JLS 8.4.1 |
| Dasar ketentuan | Tipe parameter formal adalah tipe primitif atau reference. `void` tidak termasuk dan hanya dapat muncul sebagai hasil method |
| Dilanggar jika | Tipe parameter pada constructor atau method adalah `void` |
| Contoh melanggar | `public void tambah(void jumlah) { }` |
| Contoh sesuai | `public void tambah(int jumlah) { }` |
| Pesan | `Parameter 'jumlah' pada method 'tambah' bertipe void.` Untuk constructor `Parameter 'jumlah' pada constructor 'Akun' bertipe void.` |
| Alasan dimasukkan | Grammar menerima `void` sebagai identifier biasa pada posisi tipe parameter (GD3) sehingga diperlukan rule yang menolaknya, sejajar dengan R3 pada atribut |
| Batasan | Hanya memeriksa `void`. Return type `void` pada method tetap sah. Kata kunci lain pada posisi tipe diperiksa R10 |

**R9 Nama class, atribut, method, dan parameter tidak boleh berupa kata kunci Java**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa nama yang dipilih pengguna bukan kata yang dicadangkan oleh bahasa Java |
| Objek, kategori, jenis | Class, atribut, method, dan parameter pada posisi nama, Identifier, Wajib |
| Acuan | JLS 3.8, 3.9, 3.10.3, dan 3.10.8 |
| Dasar ketentuan | Identifier tidak boleh berupa kata kunci, boolean literal, atau null literal. Pemakaian kata tersebut sebagai nama adalah compile-time error |
| Dilanggar jika | Nama sama persis dengan anggota kata kunci Java pada Bagian 6.4, termasuk tipe primitif dan `void`. Pemeriksaan peka huruf besar kecil sehingga `New` bukan kata kunci |
| Contoh melanggar | `private int new;` |
| Contoh sesuai | `private int baru;` |
| Pesan | `Nama atribut 'new' adalah kata kunci Java.` Bentuk lain `Nama class 'int' adalah kata kunci Java.`, `Nama method 'return' adalah kata kunci Java.`, dan `Nama parameter 'this' pada method 'hapus' adalah kata kunci Java.` |
| Alasan dimasukkan | Grammar hanya menolak empat reserved word (KP13) sehingga tanpa rule ini DSL menerima nama yang ditolak compiler |
| Batasan | Nama constructor tidak diperiksa karena R4 mewajibkannya sama dengan nama class yang sudah diperiksa. Kata kunci kontekstual tidak diperiksa. Empat reserved word dilaporkan sebagai syntax error dan bukan pelanggaran R9 |

**R10 Nama tipe tidak boleh berupa kata kunci Java selain tipe primitif dan void**

| Aspek | Keterangan |
|---|---|
| Tentang apa | Memeriksa bahwa nama tipe pada atribut, parameter, dan return type adalah tipe primitif atau identifier biasa dan bukan kata kunci lain |
| Objek, kategori, jenis | Atribut, method, dan parameter pada posisi tipe, Identifier, Wajib |
| Acuan | JLS 3.8, 3.9, 8.3, dan 8.4.1 |
| Dasar ketentuan | Tipe field dan parameter adalah tipe primitif atau reference. Nama tipe reference berupa identifier yang bukan kata kunci |
| Dilanggar jika | Nama tipe sama dengan kata kunci non-tipe pada Bagian 6.4. Tipe primitif dan `void` pada return type tidak dilaporkan. `void` pada tipe atribut dan tipe parameter dilaporkan oleh R3 dan R8 |
| Contoh melanggar | `private static total;` karena `static` terbaca sebagai tipe |
| Contoh sesuai | `private int total;` |
| Pesan | `Tipe 'static' pada atribut 'total' adalah kata kunci Java.` Bentuk lain `Tipe kembalian 'static' pada method 'hitung' adalah kata kunci Java.` dan `Tipe 'static' pada parameter 'jumlah' dari method 'hitung' adalah kata kunci Java.` |
| Alasan dimasukkan | Grammar menerima kata kunci sebagai nama tipe (KP7 dan KP13) sehingga kerangka seperti `private static total;` dianggap sah tanpa rule ini. Rule ini juga menyamakan perlakuan kata kunci dengan R9 |
| Batasan | Ketersediaan tipe lain tidak diperiksa (KP7). Kerangka `private static int total;` tetap dilaporkan sebagai syntax error karena modifier tambahan berada di luar ruang lingkup |

### 6.6 Rancangan Keluaran

Keluaran disusun agar pengguna dapat mengenali letak dan penyebab masalah tanpa perlu membaca kode program DSL atau menelusuri proses internal parser. Informasi yang ditampilkan disesuaikan dengan tahap pemeriksaan, mulai dari lokasi syntax error hingga rule yang dilanggar dan penjelasan setiap temuan.

#### 6.6.1 Jenis Keluaran

Jenis keluaran ditentukan oleh keberhasilan parsing. Masukan yang tidak sesuai grammar menghasilkan syntax error dan menghentikan proses, sedangkan masukan yang berhasil diparsing menghasilkan ringkasan struktur dan laporan semantic analysis.

| No | Kondisi | Tahap | Keluaran |
|---|---|---|---|
| 1 | Teks tidak sesuai grammar | Parsing | Laporan syntax error. Pemeriksaan berhenti |
| 2 | Teks sesuai grammar | Parsing | Ringkasan struktur yang terbaca |
| 3 | Teks sesuai grammar | Semantic analysis | Hasil setiap rule beserta ringkasan |

Ketika parsing berhasil, ringkasan struktur ditampilkan terlebih dahulu agar pengguna dapat memastikan elemen yang dikenali parser. Hasil tersebut kemudian diikuti laporan semantic analysis yang memuat status seluruh rule. Apabila parsing gagal, program hanya menampilkan syntax error karena belum tersedia struktur yang dapat diringkas atau diperiksa lebih lanjut.

#### 6.6.2 Format Laporan Syntax Error

Laporan syntax error muncul ketika teks masukan tidak dapat diproses sesuai grammar. Informasi yang disajikan mencakup lokasi yang terdeteksi parser, karakter yang ditemukan, token yang diharapkan, serta petunjuk perbaikan apabila pola kesalahan umum dapat dikenali.

```
SYNTAX ERROR di baris <baris>, kolom <kolom>
  <baris> | <isi baris yang salah>
            ^
Ditemukan : '<token yang ditemukan>'
Diharapkan: <daftar token yang diterima pada posisi tersebut>
Petunjuk  : <saran perbaikan, hanya ditampilkan bila tersedia>
```

| Bagian | Arti |
|---|---|
| `SYNTAX ERROR di baris, kolom` | Posisi pertama tempat parser tidak dapat melanjutkan pembacaan |
| Cuplikan baris | Isi baris yang bermasalah agar pengguna tidak perlu membuka berkas |
| Tanda `^` | Penunjuk kolom pada cuplikan |
| `Ditemukan` | Karakter yang muncul pada posisi tersebut (lihat KP6) |
| `Diharapkan` | Token yang menurut grammar boleh muncul pada posisi tersebut |
| `Petunjuk` | Saran singkat untuk kesalahan umum seperti titik koma atau kurung yang hilang |

Apabila berkas berakhir sebelum deklarasi class selesai, parser tidak memiliki karakter aktual yang dapat ditunjuk sebagai token penyebab kesalahan. Untuk kondisi tersebut, laporan menggunakan bentuk yang lebih ringkas dan menampilkan token atau bentuk lanjutan yang masih diharapkan oleh grammar.

```
SYNTAX ERROR: file berakhir sebelum class selesai.
Diharapkan: <daftar token yang diterima>
Petunjuk  : <saran perbaikan, bila tersedia>
```

Lokasi syntax error menunjukkan token pertama yang tidak dapat diterima parser dan belum tentu menunjukkan karakter yang harus diperbaiki. Sebagai contoh, titik koma yang hilang pada akhir deklarasi atribut dapat baru terdeteksi ketika parser membaca token pada baris berikutnya. Oleh karena itu, petunjuk pada laporan dapat mengarahkan pengguna untuk memeriksa deklarasi pada baris sebelumnya, sesuai batasan parser pada Bagian 4.15.

#### 6.6.3 Format Ringkasan Struktur

Setelah parsing berhasil, program menampilkan ringkasan struktur sebagai konfirmasi mengenai elemen yang berhasil dikenali. Informasi class, atribut, constructor, dan method dipisahkan agar susunan kerangka class dapat diperiksa dengan mudah.

```
PARSE OK: sintaks sesuai grammar.
Class       : [<modifier>] <nama class> (baris <baris>)
Atribut     : <jumlah>
  [Baris <baris>] [<modifier>] <tipe> <nama>
Constructor : <jumlah>
  [Baris <baris>] [<modifier>] <nama>(<daftar parameter>)
Method      : <jumlah>
  [Baris <baris>] [<modifier>] <return type> <nama>(<daftar parameter>)
```

Setiap kelompok member menampilkan jumlahnya diikuti satu baris untuk setiap member beserta nomor baris deklarasinya.

#### 6.6.4 Format Laporan Hasil Validasi

Laporan hasil validasi menunjukkan status seluruh rule, termasuk rule yang terpenuhi dan rule yang dilanggar. Apabila satu rule menemukan lebih dari satu pelanggaran, setiap temuan dicantumkan pada baris tersendiri di bawah rule yang bersangkutan. Format tersebut menjaga hasil pemeriksaan tetap terkelompok berdasarkan rule.

```
Hasil validasi per rule:
  [TERPENUHI] <kode rule>: <deskripsi rule>
  [DILANGGAR] <kode rule>: <deskripsi rule>
              Baris <baris>: <pesan pelanggaran>
              Baris <baris>: <pesan pelanggaran>

Ringkasan: <jumlah> dari <total> rule terpenuhi, <jumlah> pelanggaran.
```

| No | Ketentuan Pelaporan |
|---|---|
| 1 | Seluruh rule ditampilkan baik yang terpenuhi maupun yang dilanggar agar pengguna mengetahui rule yang telah diperiksa |
| 2 | Rule berstatus `TERPENUHI` bila tidak ada elemen yang melanggar dan `DILANGGAR` bila ada satu atau lebih pelanggaran |
| 3 | Rule ditampilkan berurutan menurut nomor rule |
| 4 | Pelanggaran di bawah satu rule diurutkan menurut nomor baris |
| 5 | Pesan menyebut nama elemen yang dilanggar |
| 6 | Untuk rule duplikasi (R2, R5, R6) pesan menyebut baris kemunculan pertama |
| 7 | Satu rule yang dilanggar beberapa elemen dilaporkan sebagai beberapa baris di bawah rule yang sama |
| 8 | Baris terakhir menampilkan jumlah rule yang terpenuhi dan jumlah seluruh pelanggaran |

#### 6.6.5 Contoh Keluaran

Contoh berikut memperlihatkan format keluaran pada beberapa kondisi masukan, mulai dari class yang memenuhi seluruh rule hingga deklarasi yang memiliki pelanggaran dan syntax error. Contoh ini merupakan ilustrasi rancangan laporan. Hasil aktual setelah implementasi dan pengujian akan dicatat pada Bagian 8.

Contoh mengilustrasikan format di atas untuk sepuluh rule. Daftar token pada baris `Diharapkan` dihitung oleh Lark dan dapat berbeda pada lingkungan yang berbeda. Keluaran aktual dicatat pada Bagian 8.

**Contoh 1 class sesuai seluruh rule**

Masukan

```
public class Mahasiswa {
    private String nama;
    private int umur;

    Mahasiswa(String nama, int umur) { }

    public String getNama() { }
    public void setNama(String nama) { }
}
```

Keluaran

```
PARSE OK: sintaks sesuai grammar.
Class       : public Mahasiswa (baris 1)
Atribut     : 2
  [Baris 2] private String nama
  [Baris 3] private int umur
Constructor : 1
  [Baris 5] Mahasiswa(String nama, int umur)
Method      : 2
  [Baris 7] public String getNama()
  [Baris 8] public void setNama(String nama)

Hasil validasi per rule:
  [TERPENUHI] R1: Atribut harus private
  [TERPENUHI] R2: Atribut tidak boleh duplikat
  [TERPENUHI] R3: Tipe atribut tidak boleh void
  [TERPENUHI] R4: Nama constructor harus sama dengan nama class
  [TERPENUHI] R5: Constructor tidak boleh memiliki signature yang sama
  [TERPENUHI] R6: Method tidak boleh memiliki signature yang sama
  [TERPENUHI] R7: Nama parameter tidak boleh duplikat
  [TERPENUHI] R8: Tipe parameter tidak boleh void
  [TERPENUHI] R9: Nama tidak boleh berupa kata kunci Java
  [TERPENUHI] R10: Nama tipe tidak boleh berupa kata kunci Java

Ringkasan: 10 dari 10 rule terpenuhi, 0 pelanggaran.
```

**Contoh 2 pelanggaran pada atribut**

Masukan

```
public class Buku {
    public String judul;
    private int tahun;
    private int tahun;
}
```

Keluaran (bagian hasil validasi)

```
Hasil validasi per rule:
  [DILANGGAR] R1: Atribut harus private
              Baris 2: Atribut 'judul' tidak private.
  [DILANGGAR] R2: Atribut tidak boleh duplikat
              Baris 4: Atribut 'tahun' sudah dideklarasikan di baris 3.
  [TERPENUHI] R3: Tipe atribut tidak boleh void
  [TERPENUHI] R4: Nama constructor harus sama dengan nama class
  [TERPENUHI] R5: Constructor tidak boleh memiliki signature yang sama
  [TERPENUHI] R6: Method tidak boleh memiliki signature yang sama
  [TERPENUHI] R7: Nama parameter tidak boleh duplikat
  [TERPENUHI] R8: Tipe parameter tidak boleh void
  [TERPENUHI] R9: Nama tidak boleh berupa kata kunci Java
  [TERPENUHI] R10: Nama tipe tidak boleh berupa kata kunci Java

Ringkasan: 8 dari 10 rule terpenuhi, 2 pelanggaran.
```

**Contoh 3 pelanggaran pada constructor, method, dan parameter**

Masukan

```
public class Akun {
    private double saldo;

    Rekening(double saldo) { }
    Akun(double saldo) { }
    Akun(double jumlah) { }

    public void setor(double jumlah, double jumlah) { }
    public double getSaldo() { }
    public double getSaldo() { }
}
```

Keluaran (bagian hasil validasi)

```
Hasil validasi per rule:
  [TERPENUHI] R1: Atribut harus private
  [TERPENUHI] R2: Atribut tidak boleh duplikat
  [TERPENUHI] R3: Tipe atribut tidak boleh void
  [DILANGGAR] R4: Nama constructor harus sama dengan nama class
              Baris 4: Constructor 'Rekening' tidak sama dengan nama class 'Akun'.
  [DILANGGAR] R5: Constructor tidak boleh memiliki signature yang sama
              Baris 6: Constructor dengan parameter (double) sudah dideklarasikan di baris 5.
  [DILANGGAR] R6: Method tidak boleh memiliki signature yang sama
              Baris 10: Method 'getSaldo()' sudah dideklarasikan di baris 9.
  [DILANGGAR] R7: Nama parameter tidak boleh duplikat
              Baris 8: Parameter 'jumlah' duplikat pada method 'setor'.
  [TERPENUHI] R8: Tipe parameter tidak boleh void
  [TERPENUHI] R9: Nama tidak boleh berupa kata kunci Java
  [TERPENUHI] R10: Nama tipe tidak boleh berupa kata kunci Java

Ringkasan: 6 dari 10 rule terpenuhi, 4 pelanggaran.
```

Constructor `Rekening` dilaporkan oleh R4 saja dan tidak diikutkan pada R5 (Bagian 6.5, batasan R5).

**Contoh 4 pelanggaran pada tipe dan kata kunci**

Masukan

```
public class Pesanan {
    private static total;
    private void data;
    private int new;
    public void tambah(void jumlah) { }
    public void hapus(int this) { }
}
```

Keluaran (bagian hasil validasi)

```
Hasil validasi per rule:
  [TERPENUHI] R1: Atribut harus private
  [TERPENUHI] R2: Atribut tidak boleh duplikat
  [DILANGGAR] R3: Tipe atribut tidak boleh void
              Baris 3: Tipe atribut 'data' adalah void.
  [TERPENUHI] R4: Nama constructor harus sama dengan nama class
  [TERPENUHI] R5: Constructor tidak boleh memiliki signature yang sama
  [TERPENUHI] R6: Method tidak boleh memiliki signature yang sama
  [TERPENUHI] R7: Nama parameter tidak boleh duplikat
  [DILANGGAR] R8: Tipe parameter tidak boleh void
              Baris 5: Parameter 'jumlah' pada method 'tambah' bertipe void.
  [DILANGGAR] R9: Nama tidak boleh berupa kata kunci Java
              Baris 4: Nama atribut 'new' adalah kata kunci Java.
              Baris 6: Nama parameter 'this' pada method 'hapus' adalah kata kunci Java.
  [DILANGGAR] R10: Nama tipe tidak boleh berupa kata kunci Java
              Baris 2: Tipe 'static' pada atribut 'total' adalah kata kunci Java.

Ringkasan: 6 dari 10 rule terpenuhi, 5 pelanggaran.
```

Tipe `void` pada baris 3 dan baris 5 dilaporkan oleh R3 dan R8 saja dan tidak diikutkan pada R10 (Bagian 6.4). Return type `void` pada baris 5 dan baris 6 sah.

**Contoh 5 syntax error**

Masukan dengan titik koma pada baris 2 yang tidak ada

```
public class Siswa {
    private String nama
}
```

Keluaran

```
SYNTAX ERROR di baris 3, kolom 1
  3 | }
    ^
Ditemukan : '}'
Diharapkan: '(' atau ';'
Petunjuk  : Periksa apakah deklarasi atribut sudah diakhiri dengan ';'.
```

Parser melaporkan `}` pada baris 3 karena itu token pertama yang tidak dapat diterima. Titik koma yang hilang berada pada baris 2 sesuai petunjuk yang ditampilkan.

---

## 7. Implementasi

Implementasi merealisasikan rancangan DSL menggunakan Python dan grammar Lark. Uraian implementasi akan mengikuti alur program dari pembacaan berkas masukan, pemuatan grammar, penanganan syntax error, pembentukan ringkasan struktur, hingga penyusunan laporan validasi. Rincian yang perlu didokumentasikan mencakup bagian-bagian berikut.

| Sub-bagian | Isi |
|---|---|
| 7.1 | Struktur program dan alur eksekusi `main.py` |
| 7.2 | Pembacaan masukan dan pemuatan grammar |
| 7.3 | Penanganan dan pelaporan syntax error |
| 7.4 | Pembentukan ringkasan struktur |
| 7.5 | Implementasi setiap rule sebagai fungsi pemeriksaan dan daftar rule |
| 7.6 | Penyusunan laporan hasil per rule |

## 8. Hasil Pengujian

Pengujian digunakan untuk mengevaluasi kesesuaian perilaku program terhadap rancangan. Cakupannya meliputi masukan valid, masukan yang melanggar setiap rule, dan masukan yang tidak sesuai dengan grammar. Hasil yang diharapkan akan dibandingkan dengan keluaran aktual untuk mengidentifikasi ketidaksesuaian atau keterbatasan implementasi. Rincian pengujian yang perlu didokumentasikan mencakup bagian-bagian berikut.

| Sub-bagian | Isi |
|---|---|
| 8.1 | Strategi pengujian yaitu kasus valid, kasus melanggar setiap rule, dan kasus syntax error |
| 8.2 | Daftar kasus uji beserta tujuan |
| 8.3 | Hasil yang diharapkan dan hasil aktual |
| 8.4 | Analisis hasil dan temuan |

---

## 9. Kesimpulan

Kesimpulan akan disusun setelah implementasi dan pengujian DSL selesai dilakukan. Pembahasan mencakup ketercapaian tujuan pengembangan, kemampuan program dalam menjalankan pemeriksaan berdasarkan sepuluh rule validasi, serta kesesuaian hasil implementasi dengan rancangan yang telah ditetapkan. Keterbatasan yang ditemukan selama proses pengembangan dan pengujian juga akan menjadi bagian dari evaluasi untuk menentukan kemungkinan pengembangan selanjutnya.

| Sub-bagian | Isi |
|---|---|
| 9.1 | Ringkasan hasil pengembangan DSL dan ketercapaian tujuan |
| 9.2 | Evaluasi kemampuan validasi berdasarkan hasil pengujian |
| 9.3 | Keterbatasan DSL dan kemungkinan pengembangan selanjutnya |

---

## Lampiran A. Glosarium

Glosarium merangkum istilah yang digunakan dalam perancangan DSL, grammar, parsing, semantic analysis, dan struktur class Java. Definisi disesuaikan dengan konteks penggunaannya dalam rancangan agar makna istilah tetap konsisten.

| Istilah | Arti |
|---|---|
| DSL (Domain-Specific Language) | Bahasa yang dirancang untuk satu bidang persoalan tertentu |
| External DSL | DSL yang memiliki grammar dan parser tersendiri di luar grammar bahasa implementasinya. Pada proyek ini, masukan `.dsl` diproses menggunakan grammar Lark dan program pemrosesnya diimplementasikan dengan Python |
| Subset sintaks deklarasi Java | Bagian dari bentuk deklarasi Java yang dipilih dan dibatasi untuk kebutuhan DSL. Tidak mencakup seluruh fitur maupun ketentuan kompilasi Java |
| Bahasa implementasi | Bahasa pemrograman yang digunakan untuk membangun program pemroses DSL. Pada proyek ini menggunakan Python 3 |
| Grammar | Kumpulan aturan formal yang menentukan bentuk teks yang sah |
| Parsing | Proses mencocokkan teks dengan grammar dan membentuk parse tree |
| Parse tree | Representasi struktur teks hasil parsing |
| Semantic analysis | Pemeriksaan makna dan kebenaran struktur pada parse tree |
| Token | Satuan dasar teks, misalnya kata kunci, identifier, atau tanda baca |
| Identifier | Nama yang dipakai untuk class, tipe, atribut, method, atau parameter |
| Kata kunci Java | Kata yang dicadangkan oleh JLS 3.9 untuk fungsi tertentu sehingga tidak dapat dipakai sebagai identifier, ditambah literal `true`, `false`, dan `null` |
| Reserved word | Pada dokumen ini adalah empat kata `class`, `public`, `private`, dan `protected` yang ditolak langsung oleh grammar |
| Modifier | Kata yang menentukan tingkat akses, misalnya `public` atau `private` |
| Body | Bagian di dalam kurung kurawal pada constructor atau method yang memuat isi pelaksanaan |
| Return type | Tipe nilai yang dikembalikan oleh sebuah method |
| Signature | Identitas sebuah method atau constructor yang dipakai untuk membedakannya dari yang lain dalam satu class |
| Override-equivalent | Dua signature yang dianggap sama menurut JLS |
| Overloading | Beberapa method atau constructor bernama sama dengan urutan tipe parameter berbeda |
| Compile-time error | Kesalahan yang membuat program ditolak pada saat kompilasi |
| Encapsulation | Prinsip menyembunyikan data internal objek dan membuka akses melalui method |
| Negative lookahead | Pola ekspresi reguler yang menolak kecocokan bila teks berikutnya sesuai pola tertentu |
| Earley dan LALR(1) | Dua algoritma parsing yang disediakan Lark |

## Daftar Pustaka

1. Oracle. The Java Language Specification, Java SE 21 Edition, Chapter 3 Lexical Structure. https://docs.oracle.com/javase/specs/jls/se21/html/jls-3.html (diakses Desember 2026)
2. Oracle. The Java Language Specification, Java SE 21 Edition, Chapter 6 Names. https://docs.oracle.com/javase/specs/jls/se21/html/jls-6.html (diakses Desember 2026)
3. Oracle. The Java Language Specification, Java SE 21 Edition, Chapter 8 Classes. https://docs.oracle.com/javase/specs/jls/se21/html/jls-8.html (diakses Desember 2026)
4. Oracle. The Java Tutorials, Controlling Access to Members of a Class. https://docs.oracle.com/javase/tutorial/java/javaOO/accesscontrol.html (diakses Desember 2026)
5. Oracle. Code Conventions for the Java Programming Language, bagian 10 Programming Practices (arsip, revisi terakhir 20 April 1999). https://www.oracle.com/java/technologies/javase/codeconventions-programmingpractices.html (diakses Desember 2026)
6. SEI CERT. The CERT Oracle Coding Standard for Java, OBJ01-J Limit accessibility of fields. https://wiki.sei.cmu.edu/confluence/spaces/java/pages/88487726/OBJ01-J.+Limit+accessibility+of+fields (diakses Desember 2026)
7. Google. Google Java Style Guide. https://google.github.io/styleguide/javaguide.html (diakses Desember 2026)
8. Checkstyle. Google's Java Style Checkstyle Coverage. https://checkstyle.org/google_style.html (diakses Desember 2026)
9. Lark Parsing Toolkit. https://pypi.org/project/lark dan https://lark-parser.readthedocs.io/ (diakses Desember 2026)
