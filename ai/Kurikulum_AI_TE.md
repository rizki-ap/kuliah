# Rancangan Kurikulum Mata Kuliah Kecerdasan Artifisial Dasar
## Program Studi S1 Teknik Elektro

Dokumen ini menjabarkan parameter kurikulum mata kuliah *Kecerdasan Artifisial Dasar* (Fundamental Artificial Intelligence) berbasis **Outcome-Based Education (OBE)**, mulai dari CPL hingga rubrik penilaian. Istilah dan alur penyusunan mengikuti materi PEKERTI (Modul 5, 10, 11, 12, 13, dan 15) serta Buku Panduan Penyusunan Kurikulum Pendidikan Tinggi (KPT) Edisi V 2024. Substansi mata kuliah mengacu pada `fundamental_ai_ee_course_summary.md`.

> **Sumber.** PEO, PLO, pemetaan PLO ke mata kuliah, bahan kajian, dan milestone kewirausahaan diambil dari **Buku Kurikulum 2024 Prodi S1 Teknik Elektro** yang telah ditandatangani (`kurikulum_te/Buku Kurikulum 2024 S1 TE signed ALL.pdf`). Struktur kurikulum dan deskripsi mata kuliah juga dicek terhadap laman prodi (https://bee.telkomuniversity.ac.id/kurikulum-2024/, diakses 15 Desember 2026). Identitas, tim pengajar, dan ambang batas mengacu pada `kurikulum_te/RPS Kecerdasan Buatan_v0.xlsx`. Istilah RPS mengikuti template RPS Telkom University (PLO, CLO, Sub-CLO).

> **Arah revisi.** Dokumen Kurikulum 2024 dan RPS v0 diperlakukan sebagai **kurikulum lama yang direvisi**, bukan batasan. Yang dipertahankan: daftar PLO prodi, template RPS Telkom, SN-Dikti, serta posisi mata kuliah (semester 5, 3 SKS). Isi mata kuliah diperbarui agar sesuai dengan penerapan AI di teknik elektro saat ini:
> 1. **AI berbasis data menjadi poros.** Mahasiswa menjalani alur lengkap data sensor → model → evaluasi → *deploy* ke ESP32, dengan JST diperkenalkan sebagai model dasar ML.
> 2. **AI klasik dipadatkan, tidak dihapus.** Pencarian, logika fuzzy, optimasi, dan penalaran probabilistik masing-masing satu pertemuan, karena tetap dipakai di perencanaan jalur, kendali, penyetelan parameter, dan diagnosis. Sistem pakar menjadi bagian dari penalaran berbasis aturan pada pertemuan fuzzy.
> 3. **Topik baru:** deret waktu dan deteksi anomali (perawatan prediktif), dasar RL untuk kendali, LLM sebagai alat rekayasa, serta AI yang andal dan bertanggung jawab.
> 4. **Dasar kebutuhan:** masukan pemangku kepentingan dalam Buku Kurikulum 2024 (otomasi berbasis AI, analitik data, pemanfaatan LLM, energi terbarukan yang dikelola AI). Perlu divalidasi ulang dengan mitra industri (PT Logicom Integrasi Teknologi) dan alumni.
>
> 5. **Tujuh benang merah** dijalankan sepanjang semester (Bagian 5.9): mengapa AI, belajar AI untuk mencerdaskan diri, cara menilai AI, istilah kunci, perkembangan AI satu dekade terakhir, metrik dan contoh sistem TE di setiap topik, serta fokus pada implementasi saat ini dengan AI masa depan sebagai pengayaan.
>
> Usulan yang melampaui Kurikulum 2024, seperti penambahan PLO dan kenaikan level kognitif, dipisahkan di Bagian 15.

---

## 1. Identitas Mata Kuliah

| Komponen | Isi |
|---|---|
| Nama mata kuliah | Kecerdasan Buatan (*Artificial Intelligence*). Dokumen ini memakai judul kerja *Kecerdasan Artifisial Dasar*; nama resmi di kurikulum adalah Kecerdasan Buatan. |
| Kode mata kuliah | ABK3FAB3 (struktur kurikulum). Bagian deskripsi mata kuliah di laman prodi masih memakai kode lama TEI3G3. |
| Program studi | S1 Teknik Elektro (*Bachelor Program of Electronics Engineering*), Telkom University |
| Rumpun mata kuliah | KK CEIS (sesuai RPS v0) |
| Bobot | 3 SKS. Kurikulum tidak menyediakan praktikum terpisah, sehingga kegiatan praktik dijalankan di dalam 3 SKS tersebut. RPS v0 mencantumkan "T = 3 SKS, P = 1 SKS", yang tidak sesuai dengan struktur kurikulum; isian RPS berikutnya sebaiknya "T = 3 SKS, P = 0". |
| Semester | 5 (ganjil), telah dikonfirmasi. Tabel paket mata kuliah tingkat III di laman prodi masih mencantumkan semester genap; tabel tersebut perlu diperbaiki. |
| Sifat | Wajib |
| Mata kuliah prasyarat | Algoritma dan Pemrograman beserta praktikumnya, Matematika Diskrit, Aljabar Linier, Probabilitas dan Statistika, Sistem Kendali (lihat Bagian 5.5) |
| Beban belajar | 1 SKS setara 45 jam kegiatan belajar per semester (Permendikbudristek 53/2023), sehingga 3 SKS ≈ 135 jam/semester. Sesuaikan dengan ketentuan terbaru (Permendiktisaintek 39/2025) dan pedoman akademik institusi. |
| Kalender | 16 minggu sesuai template RPS Telkom: minggu 1–7 pembelajaran, minggu 8 UTS, minggu 9–15 pembelajaran, minggu 16 presentasi tugas besar gabungan. Dokumen ini menomori 14 pertemuan pembelajaran; padanannya dengan minggu RPS ada di Bagian 9. |
| Media pembelajaran | Perangkat lunak: Google Colab (wajib), Jupyter Notebook (alternatif), Arduino IDE. Perangkat keras: laptop (wajib), ESP32 DevKit (papan yang sama dengan Sistem Tertanam). |
| Tim pengajar | WAC, RZD, ITQ, BAA, ASS (sesuai RPS v0). Buku Kurikulum merencanakan 9 kelas paralel dengan kapasitas ruang 45 mahasiswa (Tabel 11.6 dan 11.8), sehingga rubrik harus ringkas dan dikalibrasi antardosen. |
| Mitra pengembang RPS | PT Logicom Integrasi Teknologi (sesuai RPS v0) |
| Ambang batas | Kelulusan mahasiswa: nilai 40,01 (indeks minimal D). Keberhasilan mata kuliah: minimal 85,5% mahasiswa di atas ambang batas kelulusan (sesuai RPS v0 dan RPS prodi lainnya). |
| Dosen pengampu | *(diisi)* |

## 2. Acuan Regulasi

1. Undang-Undang Nomor 12 Tahun 2012 tentang Pendidikan Tinggi.
2. Peraturan Presiden Nomor 8 Tahun 2012 tentang Kerangka Kualifikasi Nasional Indonesia (KKNI), jenjang 6 untuk lulusan sarjana.
3. Permendikbud Nomor 3 Tahun 2020 tentang SN-Dikti (Pasal 12: komponen wajib RPS).
4. Permendikbudristek Nomor 53 Tahun 2023 tentang Penjaminan Mutu Pendidikan Tinggi (fleksibilitas bentuk dan moda pembelajaran).
5. Permendiktisaintek Nomor 39 Tahun 2025 tentang Penjaminan Mutu Pendidikan Tinggi (tujuh prinsip penilaian).
6. Permendikbudristek Nomor 39 Tahun 2021 tentang Integritas Akademik.
7. Buku Panduan Penyusunan Kurikulum Pendidikan Tinggi Edisi V (2024).
8. Buku Kurikulum 2024 Program Studi S1 Teknik Elektro, Telkom University (versi bertanda tangan).

## 3. Glosarium dan Hierarki Capaian Pembelajaran

| Istilah Indonesia | Padanan Inggris | Pengertian dalam dokumen ini |
|---|---|---|
| Profil Lulusan | Graduate Profile | Peran yang dapat dijalankan lulusan di masyarakat atau dunia kerja |
| CPL (Capaian Pembelajaran Lulusan) | PLO (*Program Learning Outcome*) | Kemampuan yang harus dimiliki seluruh lulusan program studi, mencakup ranah sikap, pengetahuan, keterampilan umum, dan keterampilan khusus |
| Kompetensi mata kuliah | Course Competency | Kemampuan yang dikembangkan mata kuliah ini, hasil analisis kompetensi (utama, pendukung, prasyarat) |
| CPMK (Capaian Pembelajaran Mata Kuliah) | CLO (*Course Learning Outcome*); istilah pada template RPS Telkom | Penjabaran CPL yang spesifik untuk mata kuliah; dapat diamati, diukur, dan dinilai |
| Sub-CPMK | Sub-CLO (istilah pada template RPS Telkom) | Kemampuan akhir yang direncanakan pada tiap tahap pembelajaran; memenuhi kriteria SMART |
| Indikator | Performance Indicator | Tanda yang dapat diamati bahwa Sub-CPMK telah tercapai |
| Bahan kajian | Course Content | Materi yang dipelajari untuk mencapai Sub-CPMK |
| Rubrik | Rubric | Panduan yang mendeskripsikan tingkat kualitas kinerja pada setiap kriteria penilaian |

**Alur penjabaran (constructive alignment):**

```
Profil Lulusan → CPL (PLO) → Kompetensi MK → CPMK (CLO) → Sub-CPMK (Sub-CLO) → Indikator
                                                              ↓
                                   Bahan kajian ← Bentuk & metode pembelajaran → Asesmen & rubrik
```

**Konvensi kode.** Dokumen ini memakai **K1–K6** untuk kompetensi mata kuliah dan **C1–C6** hanya untuk level kognitif Taksonomi Bloom revisi (C1 Mengingat, C2 Memahami, C3 Menerapkan, C4 Menganalisis, C5 Mengevaluasi, C6 Mencipta). Ranah afektif ditandai **A** dan ranah psikomotor ditandai **P**. Mengikuti template RPS Telkom University, bagian selanjutnya memakai kode **CLO-n** (= CPMK) dan **Sub-CLO-n** (= Sub-CPMK).

## 4. Profil Lulusan dan CPL Program Studi

### 4.1 Profil lulusan (PEO)

| Kode | Profil Lulusan / *Program Educational Objective* |
|---|---|
| PEO1 | Lulusan yang mampu berkiprah sebagai profesional dan mampu mengidentifikasi, menganalisis permasalahan, serta merancang dan mengimplementasikan solusi di lingkungan kerjanya. |
| PEO2 | Lulusan yang mampu berdedikasi dalam pengembangan keilmuan yang berintegritas dalam rangka melaksanakan penelitian dan pembelajaran sepanjang hayat di bidang teknik elektro dengan pendekatan interdisipliner atau multidisipliner. |
| PEO3 | Lulusan yang mampu berkiprah dalam bidang kewirausahaan dengan menciptakan inovasi-inovasi yang bermanfaat di masyarakat. |

Profesi yang dituju: tenaga profesional, peneliti, dan *technopreneur* di bidang **Sistem Elektronika, Sistem Kendali, dan Sistem Tertanam**. Karena itu, contoh aplikasi dalam mata kuliah ini diutamakan pada kendali, sistem tertanam, sensor, dan elektronika.

### 4.2 CPL / PLO Program Studi S1 Teknik Elektro

| Ranah | Kode | Label | Rumusan PLO |
|---|---|---|---|
| Sikap | PLO-01 | Religion & Ethics | Bertaqwa kepada Tuhan Yang Maha Esa, menjunjung tinggi nilai kemanusiaan berdasarkan Pancasila dan bertanggung jawab menjalankan etika profesi sebagai seorang sarjana Teknik Elektro. |
| Sikap | PLO-10 | Team work | Mampu bekerjasama dalam tim yang bersifat multidisiplin dan multikultural. |
| Pengetahuan | PLO-02 | Basic Sciences | Mampu menerapkan pengetahuan umum matematika, sains, dan TIK untuk memahami permasalahan rekayasa secara menyeluruh. |
| Pengetahuan | PLO-03 | Engineering Knowledge | Mampu menggunakan konsep elektroteknik dasar dalam memahami permasalahan rekayasa yang kompleks. |
| Pengetahuan | PLO-11 | Contemporary Issues & Long-Life learning | Memiliki wawasan mengenai perkembangan teknologi dan isu kontemporer dalam bidang elektroteknik sebagai bentuk pembelajaran sepanjang hayat. |
| Keterampilan Umum | PLO-05 | Data & Experiments | Memiliki kemampuan untuk melakukan eksperimen serta menganalisis dan menginterpretasikan data hasil eksperimen. |
| Keterampilan Umum | PLO-08 | Effective Communication | Memiliki kemampuan melakukan komunikasi ilmiah secara efektif, baik secara lisan maupun tertulis. |
| Keterampilan Umum | PLO-12 | Entrepreneurship skill | Memiliki kemampuan mengidentifikasi peluang bisnis dan merancang solusi bisnis. |
| Keterampilan Khusus | PLO-04 | Engineering Design | Mampu merancang komponen, sistem dan/atau proses untuk memenuhi kebutuhan aplikasi di bidang Teknik Elektro dalam batasan-batasan tertentu dengan mempertimbangkan sumber daya nasional dan perspektif global. |
| Keterampilan Khusus | PLO-06 | Identifying and Solving Problem | Mampu mengidentifikasi masalah dan mengimplementasikan pemikiran logis, kritis, sistematis, dan inovatif dalam pemecahan masalah di bidang Teknik Elektro. |
| Keterampilan Khusus | PLO-07 | Modern Tools Utilization | Mampu menggunakan perangkat keras dan/ atau perangkat lunak dengan menerapkan metode dan keterampilan keteknikelektroan secara tepat guna. |
| Keterampilan Khusus | PLO-09 | Engineering Planning | Memiliki kemampuan dalam merencanakan, melaksanakan dan mengevaluasi tugas kerekayasaan dalam batasan-batasan tertentu. |

Rumusan mengikuti Tabel 5.1 Buku Kurikulum 2024 yang telah ditandatangani. Laman prodi memuat rumusan PLO-09 yang berbeda ("... dengan prinsip-prinsip manajemen teknik dan pengambilan keputusan berdasarkan prinsip-prinsip ekonomi"), dan RPS v0 memakai rumusan PLO-03 dan PLO-07 yang sedikit berbeda. Untuk RPS, gunakan rumusan buku kurikulum.

### 4.3 PLO yang dibebankan pada mata kuliah ini

Pemetaan resmi ditetapkan dalam Buku Kurikulum 2024 (Tabel 6.3, pemetaan mata kuliah terhadap PLO) dan juga dipakai oleh RPS v0.

| PLO | Ranah | Wujud dalam mata kuliah | CLO |
|---|---|---|---|
| PLO-03 Engineering Knowledge | Pengetahuan | Menggunakan konsep AI untuk mengidentifikasi dan menganalisis permasalahan sistem elektronika, kendali, dan tertanam | CLO-1 |
| PLO-07 Modern Tools Utilization | Keterampilan Khusus | Mengimplementasikan algoritma AI dengan Python/Google Colab dan menerapkan model pada ESP32 | CLO-2 |
| PLO-10 Team work | Sikap | Bekerja dalam tim multidisiplin pada tugas besar gabungan semester 5 | CLO-3 |
| PLO-12 Entrepreneurship skill | Keterampilan Umum | Mengidentifikasi peluang bisnis dari solusi AI yang dikembangkan | CLO-4 |

**Bahan kajian.** Mata kuliah ini mewadahi bahan kajian **ES-14 Artificial Intelligent** dengan bobot 4, dibulatkan menjadi 3 SKS (Tabel 8.3 dan 8.4). Target levelnya **C3, C4; A2; P3**, dan bahan kajian ini dipetakan ke PLO-03, PLO-07, dan PLO-10 (Tabel 7.2). PLO-12 ditambahkan pada tingkat mata kuliah karena Kecerdasan Buatan termasuk milestone pembelajaran kewirausahaan semester 5 (Bagian 5.8).

PLO lain, yaitu PLO-01 (etika AI), PLO-05 (eksperimen), PLO-06 (pemecahan masalah), PLO-08 (presentasi), dan PLO-11 (AI generatif), tetap dilatih dalam kegiatan pembelajaran, tetapi ketercapaiannya tidak dilaporkan melalui mata kuliah ini.

## 5. Analisis Kompetensi Mata Kuliah

### 5.1 Kompetensi utama, pendukung, dan prasyarat

| Jenis | Kompetensi |
|---|---|
| **Kompetensi utama** | Mahasiswa mampu **menggunakan dan menerapkan** teknik kecerdasan buatan yang tepat untuk mengidentifikasi, menganalisis, dan menyelesaikan permasalahan sistem elektronika, kendali, dan tertanam; bekerja sama dalam tim multidisiplin; serta mengidentifikasi peluang bisnis dari solusi yang dikembangkan. |
| **Kompetensi pendukung** | (1) Menjelaskan peran dan paradigma AI dalam teknik elektro saat ini; (2) memformulasikan masalah sebagai pencarian dan perencanaan; (3) menerapkan penalaran berbasis aturan, logika fuzzy, dan probabilistik; (4) menerapkan optimasi cerdas (PSO, GA); (5) menerapkan alur kerja pembelajaran mesin pada data sensor, dengan JST sebagai model dasar, hingga deteksi anomali, CNN berbasis *transfer learning*, dan dasar RL; (6) menerapkan model pada perangkat tepi (ESP32); (7) memanfaatkan LLM sebagai alat rekayasa secara bertanggung jawab. |
| **Kompetensi prasyarat** | Pemrograman (struktur data, fungsi) dari Algoritma dan Pemrograman; graf dan logika dari Matematika Diskrit; vektor dan matriks dari Aljabar Linier; probabilitas dan teorema Bayes dari Probabilitas dan Statistika; konsep umpan balik dan PID dari Sistem Kendali. |

### 5.2 Domain kompetensi

| Domain | Wujud dalam mata kuliah |
|---|---|
| Pengetahuan | Konsep pencarian, representasi pengetahuan, penalaran tak pasti, optimasi metaheuristik, pembelajaran mesin, jaringan saraf tiruan |
| Keterampilan umum | Berpikir kritis dalam memilih metode, bekerja dalam tim proyek, menulis laporan teknis, presentasi |
| Keterampilan khusus | Mengimplementasikan algoritma AI dalam Python, menyetel pengendali dengan PSO, membangun pengendali fuzzy, men-*deploy* model ke mikrokontroler |
| Sikap | Jujur dalam penggunaan kode dan AI generatif, bertanggung jawab atas keandalan sistem yang dirancang, sadar akan dampak etis AI |

### 5.3 Struktur analisis pembelajaran

Mata kuliah ini memakai **struktur kombinasi**:

- **Hierarkis** di dalam tiap rumpun: BFS/DFS sebelum A\*; optimasi (PSO/GA) → *gradient descent* → *backpropagation*; dasar ML → JST → CNN; model terlatih → kuantisasi → *deploy* ke ESP32.
- **Klaster** antarrumpun: penalaran (K3), optimasi (K4), dan pembelajaran (K5) relatif independen dan dapat dipelajari tanpa urutan ketat. Ketiganya sama-sama bertumpu pada K1 dan K2.
- **Prosedural** pada tugas besar gabungan: formulasi masalah → representasi data → implementasi pada ESP32 → evaluasi → peluang bisnis → pelaporan.

### 5.4 Peta kompetensi

```
                                   ┌──────────────────────────────────────┐
                                   │ K6  Penerapan AI untuk TE dalam tim  │  ← kompetensi utama
                                   │     (Tubes gabungan, C3–C4, A2, P3)  │
                                   └──────────────────────────────────────┘
                                       ▲            ▲              ▲
                ┌──────────────────────┘            │              └──────────────────────┐
   ┌───────────────────────────┐   ┌───────────────────────────┐   ┌───────────────────────────┐
   │ K3 Representasi           │   │ K4 Optimasi cerdas        │   │ K5 Kecerdasan             │
   │    pengetahuan & penalaran│   │    (GA, PSO, ACO)         │   │    berbasis data (ML, JST,│
   │    (aturan, Bayes, fuzzy) │   │                           │   │    Edge AI, RL, LLM)      │
   └───────────────────────────┘   └───────────────────────────┘   └───────────────────────────┘
                ▲                               ▲                               ▲
                └───────────────────┬───────────┴───────────────────────────────┘
                     ┌───────────────────────────┐
                     │ K2 Pemecahan masalah &    │
                     │    pencarian              │
                     └───────────────────────────┘
                                    ▲
                     ┌───────────────────────────┐
                     │ K1 Dasar AI & agen cerdas │
                     └───────────────────────────┘
                                    ▲
              Prasyarat: Algoritma & Pemrograman · Matematika Diskrit · Aljabar Linier
                         · Probabilitas & Statistika · Sistem Kendali
```

### 5.5 Keterkaitan dengan mata kuliah lain (Kurikulum 2024)

**Mata kuliah prasyarat**

| Kode | Mata kuliah | SKS | Semester | Kontribusi ke mata kuliah ini |
|---|---|:---:|:---:|---|
| AZK1DAB3, AZK1IAB1 | Algoritma dan Pemrograman, beserta Praktikum | 3 + 1 | 1 | Dasar implementasi seluruh algoritma |
| AZK1JAB3 | Matematika Diskrit | 3 | 1 | Graf, pohon, dan logika untuk pencarian dan sistem pakar |
| AZK1KAB3 | Aljabar Linier | 3 | 2 | Vektor dan matriks untuk ML, PCA, dan JST |
| AZK2AAB3 | Probabilitas dan Statistika | 3 | 3 | Penalaran Bayes dan evaluasi model |
| ABK2IAB3 | Sistem Kendali | 3 | 4 | Pengendali fuzzy dan penyetelan PID dengan PSO |
| ABK2MAB3 | Teknik Pengukuran dan Akuisisi Data | 3 | 4 | Sumber data sensor untuk praktikum ML |
| ABK2CAB3 | Dasar-Dasar Mikrokomputer | 3 | 3 | Dasar penerapan model pada mikrokontroler |

**Mata kuliah paralel (semester 5)**

| Kode | Mata kuliah | SKS | Koordinasi yang disarankan |
|---|---|:---:|---|
| ABK3HAB2 | Sistem Tertanam | 2 | Anggota tugas besar gabungan. Memakai ESP32 DevKit dan Arduino IDE; praktikum Edge AI (pertemuan 11, minggu RPS 12) memakai papan yang sama dan berjalan bersamaan dengan materi *Managing Memory Space* (minggu 12 Sistem Tertanam) |
| ABK3DAB3 | Sistem IoT | 3 | Anggota tugas besar gabungan. Data sensor IoT dapat dipakai sebagai dataset praktikum ML |
| ABK3EAB1 | Praktikum Sinyal Diskrit, Otomatisasi, & IoT | 1 | Anggota tugas besar gabungan (integrasi sensor, aktuator, dan IoT) |
| ABK3BAB3 | Sinyal dan Sistem Waktu Diskret | 3 | Ekstraksi fitur sinyal untuk klasifikasi |
| ABK3CAB3 | Otomatisasi Industri | 3 | Studi kasus sistem pakar dan kendali fuzzy. Memiliki tugas besar sendiri, di luar tugas besar gabungan |

**Mata kuliah lanjutan**

| Kode | Mata kuliah | SKS | Semester | Keterkaitan |
|---|---|:---:|:---:|---|
| ABK3IAB3 | Robotika | 3 | 6 | Perencanaan jalur (A\*) dan kendali cerdas |
| UCKXBDB2 | Literasi Data | 2 | 6 | Siklus hidup data. Karena diambil **setelah** mata kuliah ini, alur kerja data (pertemuan 6) tetap harus diajarkan di sini. |
| ABK3CAC5 | Proyek Perancangan Terintegrasi | 5 | 7 | Wadah penerapan AI pada proyek desain |
| ABK4EAA4 | Tugas Akhir | 4 | 8 | Topik penelitian berbasis AI |
| ABK4ABB3 | Pembelajaran Mesin dan Aplikasi (pilihan) | 3 | 7–8 | Pendalaman ML: implementasi, penyetelan, dan evaluasi algoritma yang di sini hanya diperkenalkan |
| ABK4BBB3 | Pembelajaran Dalam dan Aplikasi (pilihan) | 3 | 7–8 | Pendalaman CNN, RNN, *transformer*, dan pelatihan jaringan dalam |
| ABK4FBB3 | Visi Komputer (pilihan) | 3 | 7–8 | Aplikasi CNN |
| ABK45BB3 | Penginderaan dan Pengolahan Sinyal Cerdas (pilihan) | 3 | 7–8 | ML untuk sinyal sensor |
| ABK4RBB3 | Sistem Energi Elektrik Cerdas (pilihan) | 3 | 7–8 | Optimasi dan prediksi di sistem energi |
| ABK4NBB3, ABK4PBB3 | Sistem Kendali Lanjut; Sistem Kendali untuk Robotik (pilihan) | 3 | 7–8 | Kendali cerdas lanjutan |

### 5.6 Deskripsi mata kuliah: versi berlaku dan usulan

#### 5.6.1 Deskripsi yang berlaku (Kurikulum 2024, dipertahankan sebagai arsip)

Disalin apa adanya dari laman Kurikulum 2024 Prodi S1 Teknik Elektro. Di laman tersebut deskripsi ini masih tercantum dengan kode lama TEI3G3.

> **ABK3FAB3 Kecerdasan Buatan / ABK3FAB3 Artificial Intelligence**
>
> Mata kuliah ini merupakan mata kuliah wajib dengan beban 3 SKS. Mata kuliah ini memberikan wawasan tentang sistem kecerdasan buatan yang diaplikasikan pada sistem kendali. Dalam mata kuliah ini membahas mengenai dasar dasar fuzzy logic controller mulai dari teori himpunan fuzzy , logika fuzzy, konsep penalaran fuzzy , fuzzy rule dan fuzzy inference system. Untuk pengenalan pola akan dibahas dasar dasar Neural network mulai single layer neuron dan perceptron , multilayer perceptron, sampai dengan algoritma pembelajaran menggunakan back propagation algorithm.
>
> This course provides insight into artificial intelligence systems that are applied to control systems. This course discusses the basic fuzzy logic controller starting from fuzzy set theory, fuzzy logic, fuzzy reasoning concepts, fuzzy rules and fuzzy inference systems. For pattern recognition, will be discussed the basics of neural networks from single layer neurons and perceptrons, multilayer perceptrons, to learning algorithms using back propagation algorithms.
>
> **Daftar Pustaka – Bibliography**
> - Jang, J. S. R., Sun, C. T., & Mizutani, E. (1997). Neuro-fuzzy and soft computing-a computational approach to learning and machine intelligence [Book Review]. IEEE Transactions on automatic control, 42(10), 1482-1484.
> - Hagan, M. T., Demuth, H. B., & Beale, M. (1997). Neural network design. PWS Publishing Co..
> - Lee, K. H. (2004). First course on fuzzy theory and applications (Vol. 27). Springer Science & Business Media.

#### 5.6.2 Usulan deskripsi baru

Format mengikuti laman prodi: paragraf Bahasa Indonesia, paragraf Bahasa Inggris, lalu daftar pustaka.

> **ABK3FAB3 Kecerdasan Buatan / ABK3FAB3 Artificial Intelligence**
>
> Mata kuliah ini merupakan mata kuliah wajib dengan beban 3 SKS yang membekali mahasiswa untuk menerapkan kecerdasan buatan pada sistem elektronika, sistem kendali, dan sistem tertanam sebagaimana dipakai di industri saat ini. Mata kuliah diawali dengan peta AI di teknik elektro dan teknik AI klasik yang tetap relevan, yaitu pencarian untuk perencanaan, logika fuzzy dan penalaran berbasis aturan untuk pengendali, optimasi cerdas (PSO dan algoritma genetika) untuk penyetelan parameter, serta penalaran probabilistik untuk diagnosis. Bagian utama mata kuliah membahas AI berbasis data: alur kerja pembelajaran mesin pada data sensor, jaringan saraf tiruan sebagai model dasar (neuron, perceptron, *multilayer perceptron*, dan *backpropagation*), pembelajaran mesin untuk sinyal dan deret waktu, deteksi anomali untuk perawatan prediktif, *convolutional neural network* dengan *transfer learning*, dan dasar *reinforcement learning* untuk kendali. Mahasiswa menerapkan model pada mikrokontroler (*edge AI*), memanfaatkan *large language model* sebagai alat bantu rekayasa dengan verifikasi yang memadai, dan menilai keandalan, keselamatan, serta etika sistem AI. Sepanjang mata kuliah, mahasiswa mempelajari mengapa AI penting bagi masyarakat, Indonesia, dan teknik elektro; cara menilai kualitas sistem AI secara umum dan untuk masalah spesifik; istilah kunci AI; serta perkembangan AI satu dekade terakhir dan kaitannya dengan produk teknik elektro. Pembelajaran dilaksanakan melalui kuliah, praktikum pemrograman dan perangkat keras, serta tugas besar gabungan bersama mata kuliah semester 5 lainnya yang mencakup identifikasi peluang bisnis.
>
> This is a compulsory 3-credit course that prepares students to apply artificial intelligence to electronic, control, and embedded systems as it is used in industry today. The course opens with a map of AI in electrical engineering and the classical techniques that remain relevant: search for planning, fuzzy logic and rule-based reasoning for controllers, intelligent optimization (particle swarm optimization and genetic algorithms) for parameter tuning, and probabilistic reasoning for diagnosis. The core of the course is data-driven AI: the machine learning workflow on sensor data, neural networks as the basic learning model (neurons, perceptrons, multilayer perceptrons, and backpropagation), machine learning for signals and time series, anomaly detection for predictive maintenance, convolutional neural networks with transfer learning, and the basics of reinforcement learning for control. Students deploy models on microcontrollers (edge AI), use large language models as engineering tools with proper verification, and assess the reliability, safety, and ethics of AI systems. Throughout the course, students learn why AI matters to society, Indonesia, and electrical engineering; how to judge the quality of an AI system in general and for a specific problem; the key terminology of AI; and the developments of the past decade and their connection to electrical engineering products. Learning is delivered through lectures, software and hardware labs, and a joint team project with other fifth-semester courses that includes identifying business opportunities.
>
> **Daftar Pustaka – Bibliography**
> - Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
> - Jang, J.-S. R., Sun, C.-T., & Mizutani, E. (1997). *Neuro-Fuzzy and Soft Computing: A Computational Approach to Learning and Machine Intelligence*. Prentice Hall.
> - Hagan, M. T., Demuth, H. B., Beale, M. H., & De Jesús, O. (2014). *Neural Network Design* (2nd ed.). Martin Hagan.
> - Lee, K. H. (2005). *First Course on Fuzzy Theory and Applications*. Springer.
> - Engelbrecht, A. P. (2007). *Computational Intelligence: An Introduction* (2nd ed.). Wiley.
> - Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow* (3rd ed.). O'Reilly.
> - Warden, P., & Situnayake, D. (2019). *TinyML*. O'Reilly.
> - Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press.

#### 5.6.3 Ringkasan perubahan

| Aspek | Deskripsi berlaku | Usulan |
|---|---|---|
| Fokus | AI untuk sistem kendali | AI sebagaimana diterapkan di sistem elektronika, kendali, dan tertanam saat ini |
| Logika fuzzy | Ada | Tetap ada (pertemuan 3), digabung dengan penalaran berbasis aturan |
| Jaringan saraf tiruan | Perceptron, MLP, *backpropagation* | Tetap ada (pertemuan 7), sebagai model dasar ML; dilanjutkan dengan CNN (pertemuan 10) |
| Pencarian, optimasi, penalaran probabilistik | Tidak ada | Ditambahkan, masing-masing satu pertemuan (pertemuan 2, 4, 5) |
| Pembelajaran mesin | Tidak ada | Alur kerja ML pada data sensor, ML untuk sinyal, deret waktu, dan deteksi anomali (pertemuan 6, 8, 9) |
| Edge AI | Tidak ada | Alur data → model → *deploy* ke ESP32 (pertemuan 11) |
| RL, LLM, AI bertanggung jawab | Tidak ada | Ditambahkan (pertemuan 12–14) |
| Bentuk pembelajaran | Tidak disebutkan | Kuliah, praktikum perangkat lunak dan perangkat keras, tugas besar gabungan semester 5 (termasuk peluang bisnis) |
| Pustaka | 3 judul; entri Jang dkk. merujuk ke ulasan buku, bukan bukunya | 8 judul; entri Jang dkk. diperbaiki ke bukunya, Hagan dkk. ke edisi ke-2 |

Catatan:

1. Usulan ini perlu diajukan melalui mekanisme peninjauan kurikulum prodi sebelum menggantikan deskripsi yang berlaku. Sampai disahkan, deskripsi 5.6.1 tetap menjadi acuan resmi.
2. Pendalaman algoritma ML dan DL tetap di mata kuliah pilihan (Bagian 5.7). Jika prodi ingin mempertahankan fokus kendali yang lebih kuat, pertemuan 12 (RL) dapat diganti dengan **sistem neuro-fuzzy (ANFIS)**, yang sejalan dengan referensi Jang dkk.

### 5.7 Batas cakupan ML dan *deep learning*

Mata kuliah ini mengajarkan **alur kerja ML secara langsung** pada data teknik elektro, dengan JST sebagai model dasar. Pendalaman algoritma, arsitektur, dan penyetelan diserahkan ke mata kuliah pilihan Pembelajaran Mesin dan Aplikasi (ABK4ABB3) serta Pembelajaran Dalam dan Aplikasi (ABK4BBB3). Dengan pembagian ini, setiap lulusan, termasuk yang tidak mengambil mata kuliah pilihan, pernah menjalani alur data → model → evaluasi → *deploy* setidaknya sekali.

| Topik | Di mata kuliah ini | Di mata kuliah pilihan (pendalaman) |
|---|---|---|
| Alur kerja ML | Fitur, label, *loss*, *gradient descent*, pembagian data, kebocoran data; *underfitting*/*overfitting* sebagai bias–varians secara intuitif; metrik regresi (MAE, RMSE, R²) dan klasifikasi (*confusion matrix*, akurasi, presisi, *recall*, F1); dipraktikkan pada data sensor | Validasi silang, regularisasi, dekomposisi bias–varians secara matematis, kurva ROC/PR lanjut |
| Jaringan saraf tiruan | Neuron, perceptron, MLP, *backpropagation*; diimplementasikan sebagai model dasar ML | Optimizer, inisialisasi, normalisasi, *dropout* |
| Algoritma ML klasik | Regresi, regresi logistik, KNN, pohon keputusan, K-Means; dipakai dengan scikit-learn pada data sinyal | Teori dan penyetelan; SVM, *ensemble*, dan algoritma lain |
| Deret waktu dan anomali | *Windowing*, fitur domain waktu/frekuensi, deteksi anomali | Model sekuensial dan metode lanjut |
| CNN | Konsep konvolusi dan *pooling*; *transfer learning* dari model terlatih | Merancang dan melatih arsitektur CNN |
| RNN dan *transformer* | Dikenali kegunaannya; LLM dipakai sebagai alat | Dipelajari dan diimplementasikan |
| RL | Agen, lingkungan, *reward*, Q-learning pada contoh kendali | Metode RL lanjut |
| *Deploy* | Kuantisasi dan *deploy* ke ESP32; ukur memori dan latensi | Optimasi model untuk perangkat tepi |

### 5.8 Tugas besar gabungan semester 5

Buku Kurikulum 2024 (Bagian 10.3, *Milestone Pembelajaran Kewirausahaan*) menetapkan **tugas besar gabungan** pada semester III/ganjil untuk empat mata kuliah: Praktikum Sinyal Diskrit, Otomatisasi, & IoT; Sistem IoT; **Kecerdasan Buatan**; dan Sistem Tertanam. Tugas besar ini menjadi milestone kewirausahaan semester 5, sehingga proyek mata kuliah ini **bukan proyek AI terpisah**, melainkan bagian dari proyek gabungan tersebut.

**Bentuk.** Satu tim mengerjakan satu produk: sistem tertanam/IoT berbasis ESP32 yang memiliki komponen kecerdasan buatan. Tim harus menunjukkan bahwa komponen AI memang diperlukan, yaitu lebih baik daripada solusi non-AI yang sederhana. Contoh: klasifikasi getaran motor untuk perawatan prediktif, pengendali fuzzy pada aktuator, deteksi anomali data sensor, atau *keyword spotting* untuk perangkat rumah pintar.

**Pembagian penilaian antarmata kuliah (usulan, perlu disepakati dosen koordinator):**

| Mata kuliah | Aspek yang dinilai |
|---|---|
| Kecerdasan Buatan | Komponen AI: pemilihan dan justifikasi metode, implementasi, evaluasi, keterbatasan dan etika (CLO-2, CLO-3); peluang bisnis (CLO-4) |
| Sistem Tertanam | Perancangan perangkat keras dan perangkat lunak tertanam; peluang bisnis (CLO-4 Sistem Tertanam) |
| Sistem IoT | Konektivitas, platform IoT, dan antarmuka pengguna |
| Praktikum Sinyal Diskrit, Otomatisasi, & IoT | Integrasi sensor, aktuator, dan sistem IoT |

**Jadwal bersama.** Proposal pada pertemuan 8 (minggu RPS 9), laporan kemajuan pada pertemuan 11 (minggu RPS 12), serta presentasi dan demonstrasi bersama pada minggu RPS 16.

**Peluang bisnis.** Disarankan satu *Lean Canvas* atau *Business Model Canvas* bersama per tim, dinilai dengan satu rubrik yang disepakati oleh Kecerdasan Buatan dan Sistem Tertanam, agar mahasiswa tidak dinilai dua kali dengan kriteria yang berbeda.

### 5.9 Benang merah lintas pertemuan

Tujuh tema berikut tidak berdiri sebagai pertemuan sendiri, tetapi dijalankan di setiap pertemuan. Rinciannya per pertemuan ada di Bagian 9.1, istilah di Lampiran A, dan perkembangan AI di Lampiran B.

| No. | Benang merah | Wujud dalam mata kuliah |
|---|---|---|
| T1 | **Apa dan mengapa AI** | Pertemuan 1: definisi AI; alasan AI dibutuhkan; manfaat bagi kemanusiaan, Indonesia (Strategi Nasional Kecerdasan Artifisial 2020–2045, SE Menkominfo No. 9/2023 tentang Etika Kecerdasan Artifisial, Peta Jalan AI Nasional yang sedang diproses menjadi Perpres), rekayasa, dan teknik elektro, **disandingkan dengan biaya dan risikonya** (konsumsi energi, dampak pada pekerjaan, penyalahgunaan, ketergantungan pada teknologi impor); peran AI di peminatan **kendali, sistem tertanam, dan elektronika**. Contoh per peminatan diulang di setiap topik (Bagian 9.1). |
| T2 | **Metakognisi: belajar AI untuk memahami cara kita belajar** | Setiap topik ditutup dengan refleksi singkat yang **tidak dinilai**. Konsep AI dipakai sebagai metafora untuk memikirkan cara belajar: menghafal soal latihan vs memahami (*overfitting* vs generalisasi), heuristik, eksplorasi vs eksploitasi dalam memilih bahan belajar, umpan balik sebagai *loss*, dan bias dalam penilaian. Dosen menegaskan bahwa ini **metafora**: JST dan algoritma lain tidak bekerja seperti otak manusia. Pertemuan 13 membahas LLM sebagai mitra belajar, bukan pengganti berpikir. |
| T3 | **Cara menilai AI** | AI yang baik adalah AI yang **sesuai tujuan**: memenuhi kebutuhan sistem dan mengungguli *baseline* sederhana, bukan sekadar skor tinggi. Pertemuan 1 memperkenalkan **kartu penilaian AI** yang diawali pertanyaan **"apakah perlu AI?"**: solusi non-AI (PID, tabel *lookup*, aturan ambang) sering lebih murah, aman, dan mudah disertifikasi. Butir kartu: kebutuhan sistem, perbandingan dengan solusi non-AI atau *baseline*, kinerja, generalisasi, ketangguhan, efisiensi sumber daya (latensi, memori, energi), kebutuhan data dan biaya, *explainability*, keselamatan, dan keadilan. Setiap topik menambahkan metrik spesifik bidangnya (Bagian 9.1), dan kartu ini **wajib dipakai dalam laporan tugas besar** (R1). |
| T4 | **Istilah kunci dan kapan dipakai** | Setiap pertemuan memperkenalkan istilahnya dan konteks pemakaiannya; dikumpulkan dalam Lampiran A. Istilah yang bermakna ganda, seperti *bias*, dibahas eksplisit. |
| T5 | **Perkembangan AI satu dekade terakhir** | Tonggak perkembangan disisipkan pada topik yang relevan dan dirangkum pada pertemuan 14, beserta kaitannya dengan proyek dan produk TE (Lampiran B). |
| T6 | **Metrik dan contoh sistem TE di setiap topik** | Setiap pertemuan memuat cara menilai hasil AI dan contoh sistem TE dari peminatan kendali, sistem tertanam, dan elektronika (Bagian 9.1). |
| T7 | **Fokus pada implementasi saat ini; AI masa depan sebagai pengayaan** | Algoritma yang diajarkan dan dinilai adalah yang dipakai di industri dan proyek di Indonesia saat ini. Topik masa depan disisipkan sebagai pengayaan singkat yang tidak dinilai (Bagian 9.1). |

## 6. Kompetensi Mata Kuliah (K1–K6)

| Kode | Kompetensi | Jenis |
|---|---|---|
| K1 | Dasar AI dan Sistem Cerdas: memahami konsep, paradigma, arsitektur, dan agen cerdas | Pendukung |
| K2 | Pemecahan Masalah Cerdas dan Pencarian: memformulasikan masalah rekayasa dan menerapkan algoritma pencarian, heuristik, dan pemenuhan kendala | Pendukung |
| K3 | Penalaran: menerapkan penalaran berbasis aturan, logika fuzzy untuk kendali, dan penalaran probabilistik (Bayes) | Pendukung |
| K4 | Optimasi Cerdas: menerapkan algoritma evolusioner dan berbasis kawanan untuk masalah optimasi rekayasa | Pendukung |
| K5 | Kecerdasan Berbasis Data: menerapkan alur kerja pembelajaran mesin pada data sensor dengan JST sebagai model dasar, ML untuk sinyal dan deret waktu, deteksi anomali, CNN berbasis *transfer learning*, dasar RL, penerapan model pada ESP32, serta memanfaatkan LLM sebagai alat rekayasa. Pendalaman algoritma ML dan DL dilakukan di mata kuliah pilihan. | Pendukung |
| K6 | Penerapan AI untuk Teknik Elektro dalam Tim: menerapkan dan menganalisis teknik AI dalam tugas besar gabungan dengan mempertimbangkan kinerja, keterbatasan, dan etika, serta mengidentifikasi peluang bisnis solusinya | Utama |

## 7. Capaian Pembelajaran Mata Kuliah (CPMK/CLO)

Satu CLO untuk setiap PLO yang dibebankan, mengikuti pola RPS prodi. Seluruh level berada dalam target bahan kajian ES-14 (C3–C4, A2, P3).

| Kode | Rumusan CLO | Kompetensi | Level | PLO |
|---|---|---|---|---|
| CLO-1 | Mahasiswa mampu **menggunakan** konsep kecerdasan buatan (agen cerdas, pencarian, logika fuzzy, penalaran probabilistik, optimasi metaheuristik, pembelajaran mesin dengan JST sebagai model dasar, deteksi anomali, pembelajaran mendalam, dan dasar RL) untuk **mengidentifikasi dan menganalisis** permasalahan rekayasa di bidang sistem elektronika, kendali, dan tertanam | K1–K5 | C3–C4 | PLO-03 |
| CLO-2 | Mahasiswa mampu **menggunakan** perangkat lunak (Python di Google Colab, pustaka ML) dan perangkat keras (ESP32) untuk **mengimplementasikan** algoritma kecerdasan buatan dan menerapkan model pada mikrokontroler secara tepat guna, termasuk memanfaatkan LLM sebagai alat bantu rekayasa dengan verifikasi yang memadai | K2–K5 | C3, P3 | PLO-07 |
| CLO-3 | Mahasiswa mampu **bekerja sama** dalam tim multidisiplin pada tugas besar gabungan semester 5 untuk menerapkan dan menganalisis solusi berbasis kecerdasan buatan, termasuk keterbatasan dan implikasi etisnya | K6 | C3–C4, A2 | PLO-10 |
| CLO-4 | Mahasiswa mampu **mengidentifikasi** peluang bisnis dari solusi kecerdasan buatan yang dikembangkan dan merumuskan usulan nilai (*value proposition*) solusinya | K6 | C4, A2 | PLO-12 |

### 7.1 Matriks CLO terhadap PLO

| CLO | PLO-03 | PLO-07 | PLO-10 | PLO-12 |
|---|:---:|:---:|:---:|:---:|
| CLO-1 | ● | | | |
| CLO-2 | | ● | | |
| CLO-3 | | | ● | |
| CLO-4 | | | | ● |

### 7.2 Kontribusi bobot penilaian terhadap PLO

Diturunkan dari matriks bobot asesmen (Bagian 10.3).

| PLO | CLO | Kontribusi |
|---|---|:---:|
| PLO-03 Engineering Knowledge | CLO-1 | **49%** |
| PLO-07 Modern Tools Utilization | CLO-2 | **37%** |
| PLO-10 Team work | CLO-3 | **6%** |
| PLO-12 Entrepreneurship skill | CLO-4 | **8%** |
| **Total** | | **100%** |

Sebagai pembanding: RPS v0 memberi CLO-4 (PLO-12) bobot 0%, sehingga PLO-12 tidak pernah terukur. RPS Sistem Tertanam memberi CLO peluang bisnis 5%.

## 8. Sub-CLO (Sub-CPMK), Indikator, dan Bobot

Setiap Sub-CLO dirumuskan dengan kata kerja operasional dan memenuhi kriteria SMART: spesifik, terukur, dapat dicapai, realistis, dan berbatas waktu. Kolom bobot mengikuti template RPS Telkom: bobot setiap Sub-CLO adalah jumlah bobot asesmen yang menilainya (rinciannya di Bagian 10.3), dan seluruhnya berjumlah 100.

| Kode | Rumusan Sub-CLO | Level | CLO | Indikator ketercapaian | Bobot (%) |
|---|---|---|---|---|:---:|
| Sub-CLO-1 | Mampu menjelaskan apa itu AI, mengapa AI dibutuhkan, serta manfaat beserta biaya dan risikonya bagi kemanusiaan, Indonesia, rekayasa, teknik elektro, dan peminatan kendali, sistem tertanam, dan elektronika; membedakan pencarian, optimasi, dan pembelajaran; menentukan kapan solusi non-AI lebih tepat; serta menggunakan kartu penilaian AI untuk menilai suatu sistem AI | C2 | CLO-1 | Memberi ≥1 contoh manfaat dan ≥1 risiko AI untuk tiap peminatan; mengklasifikasikan ≥5 aplikasi AI ke paradigma, jenis masalah, dan tempat komputasinya; menyebut ≥1 kasus ketika solusi non-AI lebih tepat; menilai satu produk AI dengan kartu penilaian | 5 |
| Sub-CLO-2 | Mampu memformulasikan masalah sebagai ruang keadaan dan menerapkan BFS, DFS, dan A\* untuk perencanaan jalur atau *routing* | C3 | CLO-1, CLO-2 | Formulasi keadaan, aksi, dan tujuan benar; A\* menemukan jalur optimal; dapat menjelaskan syarat heuristik *admissible* | 6 |
| Sub-CLO-3 | Mampu menyusun aturan IF–THEN dan merancang pengendali fuzzy (fungsi keanggotaan, basis aturan, inferensi Mamdani, defuzzifikasi) | C3 | CLO-1, CLO-2 | Pengendali fuzzy menghasilkan respons stabil pada simulasi suhu atau motor (dinilai dari *overshoot*, *settling time*, dan galat tunak); basis aturan IF–THEN konsisten dan dapat ditelusuri | 6 |
| Sub-CLO-4 | Mampu memformulasikan masalah optimasi (fungsi objektif, kendala) dan menerapkan PSO dan GA untuk penyetelan parameter, serta menganalisis konvergensinya | C3–C4 | CLO-1, CLO-2 | PID atau parameter rangkaian tersetel; grafik konvergensi PSO dan GA dibandingkan dan ditafsirkan | 6 |
| Sub-CLO-5 | Mampu menerapkan teorema Bayes dan jaringan Bayes sederhana untuk diagnosis gangguan dan fusi sensor | C3 | CLO-1 | Perhitungan probabilitas posterior benar; struktur jaringan Bayes sesuai hubungan sebab-akibat | 7 |
| Sub-CLO-6 | Mampu menerapkan alur kerja pembelajaran mesin pada data sensor (fitur dan label, fungsi *loss*, *gradient descent*, pembagian data, kebocoran data), menjelaskan *underfitting* dan *overfitting* sebagai bias dan varians, serta menilai model regresi dengan MAE, RMSE, dan R² | C3 | CLO-1, CLO-2 | Dataset dibagi tanpa kebocoran data; bias dan varians dijelaskan dari kurva latih–validasi pada model dengan kompleksitas berbeda; MAE, RMSE, dan R² dihitung dan ditafsirkan | 6 |
| Sub-CLO-7 | Mampu menjelaskan JST sebagai model dasar pembelajaran mesin (neuron, fungsi aktivasi, perceptron, *multilayer perceptron*), mengimplementasikan *backpropagation*, serta menilai klasifikasi dengan *confusion matrix*, akurasi, presisi, *recall*, dan F1 | C3 | CLO-1, CLO-2 | Perceptron diimplementasikan dari nol; MLP terlatih dengan kurva *loss* konvergen; *confusion matrix* dibaca dengan benar; presisi, *recall*, dan F1 dihitung dan ditafsirkan | 6 |
| Sub-CLO-8 | Mampu menerapkan algoritma ML klasik (regresi, regresi logistik, KNN, pohon keputusan) pada fitur sinyal dan membandingkannya dengan JST serta *baseline* menggunakan F1 (termasuk macro-F1), dengan memperhatikan ketidakseimbangan kelas | C3–C4 | CLO-1, CLO-2 | Model klasifikasi gangguan dibandingkan dengan *baseline* dan JST memakai macro-F1; dampak ketidakseimbangan kelas terhadap akurasi dijelaskan | 3 |
| Sub-CLO-9 | Mampu menerapkan pengolahan deret waktu (*windowing*, fitur domain waktu/frekuensi), *clustering*, dan deteksi anomali untuk perawatan prediktif, serta memilih ambang deteksi berdasarkan kompromi presisi–*recall* dan tingkat alarm palsu | C4 | CLO-1, CLO-2 | Anomali pada data getaran atau arus motor terdeteksi dan ditafsirkan secara fisik; ambang deteksi dipilih dengan menimbang biaya alarm palsu dan gangguan yang terlewat | 3 |
| Sub-CLO-10 | Mampu menjelaskan konsep CNN (konvolusi, *pooling*) dan menerapkan *transfer learning* untuk klasifikasi sinyal atau citra, serta mengenali kegunaan RNN dan *transformer* | C3 | CLO-1, CLO-2 | Konvolusi sederhana dihitung secara manual; model terlatih disesuaikan untuk data spektrogram atau citra dan dievaluasi | 3 |
| Sub-CLO-11 | Mampu menjalankan alur Edge AI pada ESP32: akuisisi data dari sensor, pelatihan, kuantisasi, *deploy*, serta mengukur memori, latensi, dan akurasi | C3–C4 | CLO-2 | Model berjalan di ESP32 DevKit; memori, latensi, dan akurasi dilaporkan dan dibandingkan dengan versi tidak terkuantisasi | 3 |
| Sub-CLO-12 | Mampu menjelaskan dasar *reinforcement learning* (agen, lingkungan, *reward*, Q-learning) dan menerapkannya pada contoh kendali sederhana, serta menentukan kapan RL atau kendali klasik lebih tepat | C2–C3 | CLO-1 | Q-learning pada simulasi sederhana mencapai tujuan; perbandingan dengan pendekatan kendali klasik dijelaskan | 4 |
| Sub-CLO-13 | Mampu memanfaatkan LLM sebagai alat rekayasa (penulisan kode/*firmware*, dokumentasi, agen dan *tool use*) serta memverifikasi dan menguji keluarannya | C3–C4, A2 | CLO-2 | Kesalahan pada kode hasil LLM ditemukan melalui pengujian dan diperbaiki; penggunaan LLM dinyatakan secara jujur | 3 |
| Sub-CLO-14 | Mampu menganalisis perkembangan AI satu dekade terakhir dan kaitannya dengan produk teknik elektro, serta keandalan dan tanggung jawab sistem AI (keselamatan, ketangguhan, *explainability*, bias data, konsumsi energi, etika) | C4, A2 | CLO-1 | Menghubungkan ≥3 tonggak perkembangan AI dengan produk atau proyek TE; risiko dan mitigasi diidentifikasi untuk satu studi kasus sistem AI di bidang TE | 4 |
| Sub-CLO-15 | Mampu bekerja sama dalam tim tugas besar gabungan untuk menerapkan dan menganalisis solusi AI pada sistem tertanam/IoT, serta mengidentifikasi peluang bisnisnya | C3–C4, A2, P3 | CLO-1, CLO-2, CLO-3, CLO-4 | Tugas besar memenuhi rubrik R1 dengan skor minimal "Baik" pada seluruh dimensi | 35 |
| **Total** | | | | | **100** |

## 9. Rencana Pembelajaran Mingguan

Bentuk pembelajaran: **K** = Kuliah, **P** = Praktikum, **PjBL** = *Project-Based Learning*, **CM** = *Case Method*. Moda tatap muka atau *blended* melalui LMS. Kolom **Minggu RPS** memberi padanan dengan penomoran template RPS Telkom (UTS = minggu 8, presentasi tugas besar = minggu 16).

Urutan pertemuan mengikuti alur: AI klasik yang tetap relevan (pertemuan 2–5), dilanjutkan dengan AI berbasis data. Optimasi pada pertemuan 4 memperkenalkan gagasan belajar sebagai optimasi, yang diteruskan ke *gradient descent* (pertemuan 6) dan *backpropagation* (pertemuan 7). Dengan begitu JST diajarkan sebagai model dasar ML, bukan topik tersendiri setelah UTS.

| Pertemuan | Minggu RPS | Sub-CLO | Bahan kajian | Bentuk dan metode | Pengalaman belajar mahasiswa | Penilaian |
|---|:---:|---|---|---|---|---|
| 1 | 1 | 1 | Apa itu AI dan mengapa AI; manfaat beserta biaya dan risikonya bagi kemanusiaan, Indonesia (Stranas KA, etika dan Peta Jalan AI Nasional), rekayasa, dan TE; AI di peminatan kendali, sistem tertanam, dan elektronika; paradigma AI; pencarian vs optimasi vs pembelajaran; kartu penilaian AI dan kapan tidak perlu AI; refleksi metakognitif | K: kuliah interaktif, diskusi kelompok | Memetakan aplikasi AI per peminatan dan menilai satu produk AI dengan kartu penilaian | Kuis 1 |
| 2 | 2 | 2 | Formulasi ruang keadaan; BFS, DFS, A\*, heuristik | K + P: *live coding* | Menerapkan A\* untuk perencanaan jalur robot atau *routing* | Lap. praktikum 1 |
| 3 | 3 | 3 | Penalaran berbasis aturan; himpunan fuzzy, fungsi keanggotaan, inferensi Mamdani, defuzzifikasi | K + P: simulasi | Merancang pengendali fuzzy suhu atau motor | Lap. praktikum 2 |
| 4 | 4 | 4 | Fungsi objektif dan kendala; PSO dan GA; belajar sebagai optimasi | K + P | Menyetel PID dengan PSO dan GA, lalu membandingkan konvergensinya | Lap. praktikum 3 |
| 5 | 5 | 5 | Probabilitas, teorema Bayes, jaringan Bayes, fusi sensor | K: *problem solving* terbimbing | Membangun jaringan Bayes untuk diagnosis gangguan peralatan | Kuis 2 |
| 6 | 6 | 6 | Alur kerja ML: fitur, label, *loss*, *gradient descent*, pembagian data, kebocoran data; *underfitting*/*overfitting* sebagai bias–varians; metrik regresi MAE, RMSE, R² | K + P (Google Colab) | Melatih regresi sederhana dengan *gradient descent* pada data sensor dan menelaah kurva latih-validasi | Lap. praktikum 4 |
| 7 | 7 | 7 | JST sebagai model dasar ML: neuron, fungsi aktivasi, perceptron, MLP, *backpropagation*; *confusion matrix*, akurasi, presisi, *recall*, F1 | K + P | Mengimplementasikan perceptron dari nol, lalu MLP dengan Keras/PyTorch | Lap. praktikum 5 |
| — | 8 | — | **UTS** (cakupan pertemuan 1–7) | Tes tulis | — | UTS |
| 8 | 9 | 8 | ML klasik untuk sinyal: regresi, regresi logistik, KNN, pohon keputusan; ekstraksi fitur sinyal; *baseline*, macro-F1, ketidakseimbangan kelas | K + P (scikit-learn); PjBL dimulai | Klasifikasi gangguan atau estimasi beban, dibandingkan dengan JST; **menyusun proposal tugas besar gabungan** | Lap. praktikum 6; proposal tugas besar |
| 9 | 10 | 9 | Deret waktu: *windowing*, fitur domain waktu/frekuensi; *clustering*; deteksi anomali; ambang deteksi, kompromi presisi–*recall*, alarm palsu; perawatan prediktif | K + P: CM motor industri | Mendeteksi anomali pada data getaran atau arus motor | Lap. praktikum 7 |
| 10 | 11 | 10 | CNN: konvolusi dan *pooling*; *transfer learning*; pengenalan RNN dan *transformer* | K + P | Menyesuaikan model terlatih untuk klasifikasi spektrogram suara/getaran atau citra | Lap. praktikum 8 |
| 11 | 12 | 11 | Edge AI/TinyML: akuisisi data, pelatihan, kuantisasi, *deploy*, pengukuran memori dan latensi | P: praktikum perangkat keras; PjBL | Membawa model dari data sensor hingga berjalan di ESP32 DevKit; **laporan kemajuan tugas besar gabungan** | Lap. praktikum 9; kemajuan tugas besar |
| 12 | 13 | 12 | *Reinforcement learning*: agen, lingkungan, *reward*, Q-learning; RL vs kendali klasik | K + demo simulasi | Menjalankan Q-learning pada contoh kendali sederhana | Kuis 3 |
| 13 | 14 | 13 | LLM sebagai alat rekayasa: cara kerja konseptual, *prompting*, pembuatan kode/*firmware*, agen dan *tool use*, verifikasi dan pengujian, keamanan data | K + P: CM | Memakai LLM untuk tugas *firmware* atau analisis data, lalu menguji dan merefleksikan hasilnya | Refleksi tertulis |
| 14 | 15 | 14 | Perkembangan AI 2016–2026 dan kaitannya dengan produk TE; AI andal dan bertanggung jawab: keselamatan, ketangguhan, *explainability*, bias data, konsumsi energi, etika dan integritas | K: diskusi, CM | Menghubungkan tonggak perkembangan AI dengan produk TE dan menganalisis risiko satu studi kasus untuk tugas besar | Kuis 4 |
| — | 16 | 15 | **Presentasi dan demonstrasi tugas besar gabungan** bersama Sistem Tertanam, Sistem IoT, dan Praktikum Sinyal Diskrit, Otomatisasi, & IoT | Presentasi, demo | Mempresentasikan solusi, termasuk *canvas* peluang bisnis | Tugas besar gabungan |

### 9.1 Cara menilai AI, contoh sistem TE, dan pengayaan per pertemuan

Kolom contoh mengutamakan implementasi yang dipakai di industri dan proyek di Indonesia saat ini (benang merah T6 dan T7). Kolom pengayaan berisi topik masa depan yang disisipkan singkat dan **tidak dinilai**. Kolom refleksi menjalankan benang merah T2; isinya metafora untuk memikirkan cara belajar dan tidak dinilai.

| Pertemuan | Cara menilai AI (metrik) | Contoh sistem TE (kendali · tertanam · elektronika) | Pengayaan masa depan (tidak dinilai) | Refleksi metakognitif (tidak dinilai) |
|---|---|---|---|---|
| 1 | Kartu penilaian umum, diawali "apakah perlu AI?": kebutuhan sistem, perbandingan dengan solusi non-AI, kinerja, generalisasi, ketangguhan, latensi/memori/energi, kebutuhan data, *explainability*, keselamatan | Pengatur kecepatan motor · perangkat *wake-word* · inspeksi visual PCB | Arah AI menurut Peta Jalan AI Nasional | Apa bedanya menghafal dan memahami? |
| 2 | Optimalitas, kelengkapan, jumlah simpul yang dieksplorasi, biaya jalur | Perencanaan jalur AGV/robot · *routing* jaringan sensor · *autorouting* PCB | Perencanaan multi-agen | Heuristik: jalan pintas berpikir yang berguna, kapan menyesatkan |
| 3 | *Overshoot*, *settling time*, galat tunak, IAE | Pengendali fuzzy motor/pemanas · AC dan *rice cooker* fuzzy · kompensasi nonlinier sensor | Sistem neuro-fuzzy (ANFIS) | Berpikir dengan kategori bertingkat, bukan hitam-putih |
| 4 | Nilai *fitness* terbaik, kecepatan konvergensi, konsistensi antar-run (rerata ± simpangan baku) | Penyetelan PID · MPPT panel surya · desain filter dan antena | Metaheuristik hibrida, optimasi berbantuan ML | Mencoba banyak kemungkinan vs memperbaiki satu jawaban |
| 5 | Kebenaran posterior, kalibrasi, alarm palsu vs gangguan terlewat | Diagnosis gangguan transformator · fusi sensor IMU · diagnosis kesalahan rangkaian | Pemrograman probabilistik | Memperbarui keyakinan saat ada bukti baru |
| 6 | MAE, RMSE, R²; galat latih vs validasi; bias–varians | Estimasi *state of charge* baterai · kalibrasi sensor · prakiraan beban | AutoML | Belajar dari umpan balik; bahaya menghafal soal latihan |
| 7 | *Confusion matrix*, akurasi, presisi, *recall*, F1 | Klasifikasi kondisi motor · pengenalan gestur dari IMU · klasifikasi sinyal sensor | *Foundation model* | Membaca kesalahan sendiri secara sistematis |
| 8 | Macro-F1 terhadap *baseline*, ketidakseimbangan kelas, waktu inferensi | Klasifikasi jenis gangguan · klasifikasi modulasi · deteksi komponen cacat | *Ensemble* dan *gradient boosting* modern | Membandingkan cara belajar secara adil |
| 9 | Presisi–*recall* pada berbagai ambang, tingkat alarm palsu, waktu deteksi | Perawatan prediktif motor dan pompa · pemantauan kualitas daya · deteksi anomali pada *smart meter* | Model *transformer* untuk deret waktu | Menyadari pola yang tidak biasa |
| 10 | F1, ukuran model (jumlah parameter), akurasi setelah *transfer learning* | Kontrol visual robot · *keyword spotting* · inspeksi visual PCB | *Vision transformer*, model multimodal | Memanfaatkan pengetahuan lama untuk masalah baru |
| 11 | Penurunan akurasi setelah kuantisasi, latensi (ms), RAM/*flash*, energi per inferensi | Node sensor cerdas · perangkat suara pada ESP32 · sensor dengan inti ML terpadu | NPU dan akselerator AI, akselerasi FPGA, komputasi neuromorfik | Bekerja dengan sumber daya terbatas |
| 12 | Imbalan kumulatif, jumlah episode hingga konvergen, kepatuhan batas keselamatan | Manajemen energi HVAC · pengisian baterai · kendali motor (simulasi) | *Deep RL*, *sim-to-real* | Eksplorasi vs eksploitasi dalam belajar |
| 13 | Persentase kode lolos uji, kesalahan/halusinasi yang ditemukan, waktu yang dihemat | Draf *firmware* · tanya-jawab *datasheet* · pembuatan kasus uji | Agen AI otonom untuk rekayasa | LLM sebagai mitra belajar, bukan pengganti berpikir |
| 14 | Ketangguhan, *explainability*, keadilan, jejak energi | ADAS · chip akselerator AI · *smart grid* | Arah AI satu dekade ke depan | Bias dalam penilaian kita sendiri |

## 10. Opsi Asesmen

### 10.1 Teknik asesmen per ranah

| Ranah | Teknik | Instrumen | Digunakan untuk |
|---|---|---|---|
| Pengetahuan | Tes tulis (pilihan ganda, uraian, hitungan), kuis LMS | Kunci jawaban, rubrik holistik (R5) | CLO-1 |
| Keterampilan | Unjuk kerja: praktikum, implementasi kode, demo | Rubrik kunci (R2), rubrik analitik (R1) | CLO-1, CLO-2 |
| Keterampilan umum | Presentasi, laporan teknis | Rubrik skala persepsi (R3), dimensi peluang bisnis pada R1 | CLO-3, CLO-4 |
| Sikap | Penilaian diri dan antarteman, observasi | Rubrik skala persepsi (R4) | CLO-3 |

Penilaian **formatif** (kuis, laporan praktikum, proposal dan kemajuan tugas besar) dipakai untuk memberi umpan balik selama semester. Penilaian **sumatif** (UTS, tugas besar gabungan) dipakai untuk mengukur ketercapaian CLO.

### 10.2 Perbandingan opsi pembobotan

| Komponen | Opsi A: Berbasis proyek *(direkomendasikan)* | Opsi B: Konvensional | Opsi C: Portofolio |
|---|:---:|:---:|:---:|
| Kuis | 15% | 15% | 10% |
| Praktikum dan tugas | 30% | 15% | 40% (portofolio praktikum) |
| Partisipasi dan diskusi | — | 10% | — |
| UTS | 20% | 25% | — |
| UAS (tes tulis) | — | 30% | — |
| Tugas besar gabungan | 35% | 5% | 40% |
| Penilaian diri dan antarteman | (di dalam proyek) | — | 10% |
| **Total** | **100%** | **100%** | **100%** |

| Opsi | Kelebihan | Keterbatasan |
|---|---|---|
| A | Paling selaras dengan tugas besar gabungan semester 5 serta CLO-3 dan CLO-4; autentik dan mendorong SCL; ada UTS untuk menjaga penguasaan konsep klasik | Beban penilaian proyek tinggi; memerlukan rubrik yang dikalibrasi antarpenilai |
| B | Sesuai rentang bobot umum pada Modul 15 PEKERTI (UTS 25–30%, UAS 30–35%); mudah dikelola untuk kelas besar | Kurang mampu mengukur kerja tim (PLO-10) dan peluang bisnis (PLO-12); berisiko mendorong hafalan |
| C | Menunjukkan perkembangan kompetensi secara longitudinal; mendorong refleksi | Tidak ada tes individual terstandar; rentan terhadap ketergantungan pada anggota tim |

**Rekomendasi:** gunakan **Opsi A**. Bobot UAS tertulis dialihkan ke tugas besar gabungan karena PLO-10 dan PLO-12 hanya dapat diukur secara valid melalui proyek tim. Komposisinya juga dekat dengan pola RPS prodi: RPS v0 memberi Tubes 50%, dan RPS Sistem Tertanam memberi laporan dan presentasi Tubes 50%.

### 10.3 Matriks bobot asesmen per CLO (Opsi A)

Kategori mengikuti template RPS Telkom: Aktivitas Partisipatif, Kognitif/Pengetahuan, dan Hasil Proyek.

| Kategori | Komponen | CLO-1 | CLO-2 | CLO-3 | CLO-4 | Total |
|---|---|:---:|:---:|:---:|:---:|:---:|
| Aktivitas Partisipatif | Praktikum (9 laporan) dan refleksi penggunaan LLM (pertemuan 13), masing-masing 3% | — | 30 | — | — | 30 |
| Kognitif/Pengetahuan | Kuis 1 (3%), kuis 2–4 (masing-masing 4%) | 15 | — | — | — | 15 |
| Kognitif/Pengetahuan | UTS | 20 | — | — | — | 20 |
| Hasil Proyek | Tugas besar gabungan (rubrik R1) | 14 | 7 | 6 | 8 | 35 |
| **Total per CLO** | | **49** | **37** | **6** | **8** | **100** |

Nilai ketercapaian setiap CLO dihitung dari komponen yang memetakannya dan menjadi dasar pelaporan ketercapaian PLO. Ambang batas kelulusan mahasiswa 40,01 (indeks minimal D); mata kuliah dinyatakan berhasil bila minimal 85,5% mahasiswa berada di atas ambang batas.

**Rincian bobot per Sub-CLO.** Bobot pada Bagian 8 diturunkan dari tabel berikut.

| Sub-CLO | Kuis | Praktikum/tugas | UTS | Tugas besar | Total |
|---|:---:|:---:|:---:|:---:|:---:|
| 1 | 3 | — | 2 | — | 5 |
| 2 | — | 3 | 3 | — | 6 |
| 3 | — | 3 | 3 | — | 6 |
| 4 | — | 3 | 3 | — | 6 |
| 5 | 4 | — | 3 | — | 7 |
| 6 | — | 3 | 3 | — | 6 |
| 7 | — | 3 | 3 | — | 6 |
| 8 | — | 3 | — | — | 3 |
| 9 | — | 3 | — | — | 3 |
| 10 | — | 3 | — | — | 3 |
| 11 | — | 3 | — | — | 3 |
| 12 | 4 | — | — | — | 4 |
| 13 | — | 3 | — | — | 3 |
| 14 | 4 | — | — | — | 4 |
| 15 | — | — | — | 35 | 35 |
| **Total** | **15** | **30** | **20** | **35** | **100** |

### 10.4 Prinsip penilaian

Seluruh asesmen dirancang memenuhi tujuh prinsip penilaian Permendiktisaintek 39/2025:

| Prinsip | Penerapan |
|---|---|
| Valid | Setiap instrumen dipetakan ke Sub-CLO dan CLO tertentu (Bagian 10.3) |
| Reliabel | Rubrik analitik dengan deskriptor jelas; kalibrasi antarpenilai sebelum penilaian proyek |
| Transparan | Rubrik dan bobot dibagikan pada pertemuan pertama dan tersedia di LMS |
| Akuntabel | Nilai didokumentasikan per komponen dan per CLO |
| Berkeadilan | Penilaian kontribusi individu dalam tim (R4) agar nilai proyek tidak seragam bila kontribusi berbeda |
| Objektif | Indikator berupa bukti teramati: kode berjalan, metrik, grafik |
| Edukatif | Umpan balik tertulis pada setiap laporan praktikum dan pada tahap proposal serta kemajuan tugas besar |

## 11. Rubrik Penilaian

### R1. Rubrik analitik tugas besar gabungan (CLO-1, CLO-2, CLO-3, CLO-4)

Skala: 4 = Sangat Baik, 3 = Baik, 2 = Cukup, 1 = Kurang. Rubrik ini hanya menilai bagian tugas besar yang menjadi tanggung jawab Kecerdasan Buatan (Bagian 5.8). Dimensi teknis yang dikerjakan secara individu maupun tim dinilai sebagai penguasaan AI (CLO-1, CLO-2); CLO-3 hanya menilai kerja sama tim. Laporan wajib memuat **kartu penilaian AI** (Bagian 5.9, T3), termasuk perbandingan dengan solusi non-AI atau *baseline* sederhana.
**Nilai tugas besar = Σ (poin maksimum dimensi × skor / 4)**, menghasilkan nilai 0–35 yang langsung masuk ke nilai akhir.

| Dimensi | CLO | Poin maks | Sangat Baik (4) | Baik (3) | Cukup (2) | Kurang (1) |
|---|:---:|:---:|---|---|---|---|
| Formulasi masalah dan justifikasi metode AI | CLO-1 | 4 | Masalah TE dirumuskan jelas dan terukur; kebutuhan akan AI dibuktikan: solusi non-AI atau *baseline* sederhana dicoba atau dianalisis dan terbukti tidak cukup | Masalah jelas; kebutuhan AI dijelaskan secara logis tanpa perbandingan dengan solusi non-AI | Masalah kurang spesifik; justifikasi lemah | Masalah tidak jelas; metode dipilih tanpa alasan |
| Data dan model | CLO-1 | 5 | Data dikumpulkan atau dipilih dengan tepat, praproses terdokumentasi, pembagian data bebas kebocoran; model dan parameternya dipilih dengan alasan yang jelas | Data dan model tepat dengan kekurangan kecil | Data kurang representatif atau terdapat kebocoran data; pemilihan model kurang beralasan | Data atau model tidak sesuai |
| Implementasi dan integrasi pada ESP32/IoT | CLO-2 | 7 | Komponen AI berjalan penuh di perangkat dan terintegrasi dengan sistem tertanam/IoT; kode terstruktur dan dapat direproduksi | Berjalan dan terintegrasi dengan kekurangan minor | Berjalan sebagian atau belum terintegrasi | Tidak berjalan |
| Evaluasi hasil, keterbatasan, dan etika | CLO-1 | 5 | Kartu penilaian AI lengkap; metrik sesuai masalah dengan pembanding (*baseline* atau solusi non-AI), hasil dianalisis kritis dan didukung grafik; mode kegagalan, risiko keselamatan, dan isu etis diidentifikasi beserta mitigasinya | Evaluasi tepat; keterbatasan disebut tanpa mitigasi | Metrik kurang tepat atau analisis dangkal | Tidak ada evaluasi yang bermakna |
| Kerja tim, presentasi, dan dokumentasi | CLO-3 | 6 | Pembagian peran jelas dan tercatat di log kontribusi; skor penilaian antarteman (R4) baik; presentasi runtut; laporan lengkap | Baik dengan kekurangan kecil | Peran kurang jelas atau kontribusi tidak merata; presentasi atau laporan kurang lengkap | Tidak memadai |
| Peluang bisnis dan *value proposition* | CLO-4 | 8 | Peluang bisnis diturunkan dari masalah teknik yang nyata dan kebutuhan pelanggan yang masuk akal, didukung data; segmen pelanggan, *value proposition*, dan pembeda dari solusi yang ada dirumuskan jelas dalam *canvas* | Peluang dan *value proposition* jelas, dukungan data terbatas | Peluang bisnis disebut secara umum tanpa *value proposition* yang jelas | Tidak ada |
| **Total** | | **35** | | | | |

### R2. Rubrik kunci laporan praktikum (CLO-2)

Rubrik kunci dipakai karena praktikum dinilai sembilan kali untuk banyak mahasiswa. Rubrik ini hanya memuat indikator esensial.

| Indikator kunci | 4 | 3 | 2 | 1 |
|---|---|---|---|---|
| Implementasi berjalan benar | Seluruh bagian berjalan dan hasil benar | Sebagian besar benar | Berjalan dengan kesalahan berarti | Tidak berjalan |
| Analisis hasil | Hasil dijelaskan dan dikaitkan dengan konsep | Hasil dijelaskan tanpa kaitan konsep | Hanya menampilkan hasil | Tidak ada analisis |
| Eksperimen parameter atau perbandingan | Variasi parameter atau perbandingan metode dilakukan dan disimpulkan | Dilakukan tanpa kesimpulan jelas | Dilakukan minimal | Tidak dilakukan |
| Kesimpulan | Kesimpulan tepat dan didukung data | Kesimpulan tepat, dukungan data kurang | Kesimpulan umum | Tidak ada atau salah |

Nilai laporan = (jumlah skor / 16) × 100.

### R3. Rubrik skala persepsi presentasi (CLO-3)

Digunakan sebagai alat bantu penilai untuk dimensi kerja tim, presentasi, dan dokumentasi pada R1.

| Aspek | 1 | 2 | 3 | 4 |
|---|:---:|:---:|:---:|:---:|
| Sistematika penyajian | ☐ | ☐ | ☐ | ☐ |
| Kejelasan penjelasan teknis | ☐ | ☐ | ☐ | ☐ |
| Kualitas visual (grafik, diagram) | ☐ | ☐ | ☐ | ☐ |
| Kemampuan menjawab pertanyaan | ☐ | ☐ | ☐ | ☐ |
| Manajemen waktu | ☐ | ☐ | ☐ | ☐ |

### R4. Rubrik penilaian diri dan antarteman (sikap, CLO-3)

Setiap anggota tim menilai dirinya dan setiap rekan setim. Rata-rata skor menjadi salah satu masukan skor individu pada dimensi *Kerja tim, presentasi, dan dokumentasi* di R1 (CLO-3), bersama log kontribusi dan observasi dosen.

| Aspek | 1 (Kurang) | 2 (Cukup) | 3 (Baik) | 4 (Sangat Baik) |
|---|:---:|:---:|:---:|:---:|
| Kontribusi terhadap pekerjaan tim | ☐ | ☐ | ☐ | ☐ |
| Tanggung jawab dan ketepatan waktu | ☐ | ☐ | ☐ | ☐ |
| Kerja sama dan komunikasi | ☐ | ☐ | ☐ | ☐ |
| Kejujuran (termasuk atribusi kode dan penggunaan AI generatif) | ☐ | ☐ | ☐ | ☐ |

Konversi yang disarankan ke skor dimensi R1: rata-rata 3,5–4,0 → 4; 2,5–3,4 → 3; 1,5–2,4 → 2; di bawah 1,5 → 1. Dosen dapat menyesuaikan skor berdasarkan log kontribusi dan observasi.

### R5. Rubrik holistik soal uraian UTS dan kuis (CLO-1)

| Skor | Deskriptor |
|---|---|
| 4 | Jawaban benar dan lengkap; konsep tepat; langkah penyelesaian runtut dan dijelaskan |
| 3 | Jawaban benar dengan kekurangan kecil pada penjelasan atau langkah |
| 2 | Sebagian jawaban benar; terdapat miskonsepsi atau langkah yang hilang |
| 1 | Jawaban sebagian besar salah, tetapi menunjukkan upaya yang relevan |
| 0 | Tidak menjawab atau tidak relevan |

## 12. Kebijakan Integritas Akademik dan Penggunaan AI Generatif

Selaras dengan Permendikbudristek 39/2021 dan panduan UNESCO (2023) tentang AI generatif dalam pendidikan:

1. Mahasiswa **boleh** menggunakan AI generatif sebagai alat bantu, kecuali pada UTS dan kuis.
2. Setiap penggunaan AI generatif **wajib dinyatakan** dalam laporan: alat yang digunakan, untuk bagian apa, dan bagaimana hasilnya diverifikasi.
3. Mahasiswa bertanggung jawab penuh atas kebenaran setiap kode dan klaim dalam laporannya.
4. Kode dari sumber lain wajib diberi atribusi.
5. Pelanggaran ditangani sesuai pedoman akademik institusi dan tercermin pada dimensi kejujuran (R4) serta dimensi etika (R1).

## 13. Daftar Referensi

**Utama**
1. Russell, S., & Norvig, P. *Artificial Intelligence: A Modern Approach*. Pearson.
2. Engelbrecht, A. P. *Computational Intelligence: An Introduction*. Wiley.
3. Ross, T. J. *Fuzzy Logic with Engineering Applications*. Wiley.
4. Géron, A. *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow*. O'Reilly.

**Pendukung**
5. Bishop, C. M. *Pattern Recognition and Machine Learning*. Springer.
6. Warden, P., & Situnayake, D. *TinyML*. O'Reilly.
7. Sutton, R. S., & Barto, A. G. *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press.

**Rujukan penyusunan kurikulum**
8. Direktorat Pembelajaran dan Kemahasiswaan, Ditjen Diktiristek (2024). *Panduan Penyusunan Kurikulum Pendidikan Tinggi*, Edisi V.
9. Biggs, J., & Tang, C. (2011). *Teaching for Quality Learning at University* (4th ed.). Open University Press.
10. Anderson, L. W., & Krathwohl, D. R. (2001). *A Taxonomy for Learning, Teaching, and Assessing*. Longman.
11. Modul PEKERTI: Modul 5 (Kurikulum OBE), 10 (Analisis Kompetensi), 11 (Bentuk dan Metode Pembelajaran), 12 (Metode Pemberian Tugas), 13 (Asesmen dan Evaluasi), 15 (Pengembangan RPS).

## 14. Kesesuaian dengan Komponen Wajib RPS

Dokumen ini memuat bahan untuk kesepuluh komponen wajib RPS (Pasal 12 Permendikbud 3/2020):

| No. | Komponen wajib RPS | Bagian dalam dokumen ini |
|---|---|---|
| 1 | Identitas mata kuliah | Bagian 1 |
| 2 | CPL yang dibebankan | Bagian 4 |
| 3 | Kemampuan akhir (CLO/CPMK, Sub-CLO/Sub-CPMK) | Bagian 7 dan 8 |
| 4 | Bahan kajian | Bagian 9 |
| 5 | Metode pembelajaran | Bagian 9 |
| 6 | Waktu | Bagian 1 dan 9 |
| 7 | Pengalaman belajar mahasiswa | Bagian 9 |
| 8 | Kriteria dan indikator penilaian | Bagian 8 dan 11 |
| 9 | Bobot penilaian | Bagian 10 |
| 10 | Daftar referensi | Bagian 13 |

Langkah selanjutnya:

1. Menyepakati pembagian penilaian dan jadwal tugas besar gabungan dengan dosen Sistem Tertanam, Sistem IoT, dan Praktikum Sinyal Diskrit, Otomatisasi, & IoT (Bagian 5.8).
2. Mengajukan usulan deskripsi mata kuliah (Bagian 5.6.2) untuk menggantikan deskripsi yang berlaku.
3. Menuangkan isi dokumen ini ke template RPS Telkom University sebagai pengganti RPS v0, sekaligus membersihkan sisa template pada RPS v0 (lembar *Rubrik RPL*, *Peta Capaian Pembelajaran* contoh Metode Penelitian, dan deskripsi tugas CLO-1 yang membahas aljabar Boolean).

## 15. Usulan Revisi di Luar Kurikulum 2024

Usulan berikut melampaui ketentuan Buku Kurikulum 2024 dan memerlukan persetujuan prodi melalui peninjauan kurikulum. Isi dokumen di atas tetap berlaku tanpa usulan ini.

| No. | Usulan | Alasan |
|---|---|---|
| 1 | Menambahkan **PLO-05 (Data & Experiments)** ke pemetaan mata kuliah ini, dengan CLO baru: *mampu melakukan eksperimen pelatihan dan evaluasi model AI pada data hasil pengukuran serta menginterpretasikan hasilnya* | AI masa kini berbasis data. Pertemuan 6–11 dan praktikumnya sudah melatih kemampuan eksperimen dan interpretasi data, tetapi ketercapaiannya belum dapat dilaporkan |
| 2 | Menaikkan target level bahan kajian ES-14 dari **C3–C4** menjadi **C3–C5** | Insinyur perlu **mengevaluasi** apakah sebuah model cukup andal untuk sistem nyata (Sub-CLO-11, 13, dan 14) |
| 3 | Mengganti deskripsi mata kuliah resmi dengan usulan Bagian 5.6.2 | Deskripsi lama hanya mencakup logika fuzzy dan JST untuk sistem kendali |
| 4 | Menetapkan ESP32 DevKit sebagai perangkat bersama untuk semester 5 | Memudahkan tugas besar gabungan dan praktikum Edge AI |
| 5 | Memvalidasi isi revisi dengan mitra industri (PT Logicom Integrasi Teknologi), alumni, dan kelompok keahlian terkait | Memastikan topik baru (perawatan prediktif, Edge AI, LLM) sesuai kebutuhan pengguna lulusan |

## Lampiran A. Kamus Istilah AI

Istilah diperkenalkan pada pertemuan yang tercantum dan dipakai ulang sesudahnya (benang merah T4).

| Istilah | Arti singkat | Kapan dipakai | Pertemuan |
|---|---|---|:---:|
| Kecerdasan buatan (AI) | Sistem yang melakukan tugas yang biasanya memerlukan kecerdasan manusia | Istilah payung; sebut paradigmanya bila perlu lebih tepat | 1 |
| Agen cerdas | Entitas yang mengamati lingkungan dan bertindak untuk mencapai tujuan | Membahas sistem AI yang berinteraksi dengan lingkungan | 1 |
| Pencarian / optimasi / pembelajaran | Menemukan solusi di ruang keadaan / meminimalkan atau memaksimalkan fungsi objektif / mengestimasi model dari data | Menentukan jenis masalah sebelum memilih metode | 1 |
| Kartu penilaian AI | Daftar periksa untuk menilai apakah AI sesuai tujuan, diawali pertanyaan "apakah perlu AI?" | Memilih dan menilai solusi AI, termasuk di laporan tugas besar | 1 |
| Sesuai tujuan (*fit for purpose*) | Memenuhi kebutuhan sistem dan lebih baik dari *baseline*, bukan sekadar skor tinggi | Menyimpulkan apakah suatu AI "baik" | 1 |
| Heuristik | Perkiraan yang memandu pencarian ke arah solusi | Pencarian terinformasi (A\*) | 2 |
| *Admissible* | Heuristik yang tidak pernah melebihi biaya sebenarnya | Menjamin A\* menemukan solusi optimal | 2 |
| Fungsi keanggotaan | Derajat suatu nilai termasuk ke dalam himpunan fuzzy | Logika fuzzy | 3 |
| Defuzzifikasi | Mengubah keluaran fuzzy menjadi nilai tegas | Keluaran pengendali fuzzy | 3 |
| Fungsi objektif / *fitness* | Ukuran kualitas solusi yang dioptimasi | PSO, GA, dan optimasi umumnya | 4 |
| Optimum lokal / global | Solusi terbaik di sekitar / di seluruh ruang pencarian | Menilai hasil optimasi | 4 |
| Konvergensi | Kondisi solusi tidak lagi membaik secara berarti | Optimasi dan pelatihan model | 4 |
| *Prior* / *posterior* | Keyakinan sebelum / sesudah melihat bukti | Penalaran Bayes | 5 |
| Model | Fungsi yang memetakan masukan ke keluaran, dipelajari dari data | Seluruh topik ML | 6 |
| Parameter / hiperparameter | Nilai yang dipelajari dari data / nilai yang ditetapkan perancang | Membedakan apa yang dilatih dan apa yang disetel | 6 |
| Fitur / label | Besaran masukan / jawaban yang benar | Menyiapkan data terawasi | 6 |
| Pelatihan / inferensi | Proses belajar dari data / pemakaian model untuk memprediksi | Membedakan biaya komputasi saat belajar dan saat dipakai | 6 |
| Fungsi *loss* | Ukuran kesalahan prediksi yang diminimalkan saat pelatihan | Pelatihan model | 6 |
| *Gradient descent* | Memperbarui parameter searah penurunan *loss* | Pelatihan regresi dan JST | 6 |
| Generalisasi | Kemampuan model bekerja baik pada data baru | Tujuan utama ML | 6 |
| *Overfitting* | Model terlalu menyesuaikan data latih sehingga buruk pada data baru (varians tinggi) | Galat validasi jauh di atas galat latih | 6 |
| *Underfitting* | Model terlalu sederhana sehingga buruk di data latih maupun baru (bias tinggi) | Galat latih dan validasi sama-sama tinggi | 6 |
| Bias | Tiga arti: (1) bobot konstanta pada neuron; (2) kesalahan sistematis model yang terlalu sederhana; (3) ketimpangan pada data atau hasil terhadap kelompok tertentu | Selalu sebut arti yang dimaksud | 6, 7, 14 |
| Varians | Kepekaan model terhadap perubahan data latih | Bersama bias saat menjelaskan *overfitting* | 6 |
| Kebocoran data | Informasi dari data uji ikut masuk ke pelatihan | Memeriksa apakah hasil evaluasi terlalu optimis | 6 |
| MAE / RMSE / R² | Rata-rata galat absolut / akar rata-rata galat kuadrat / proporsi variasi yang dijelaskan model | Menilai model regresi | 6 |
| *Baseline* | Model pembanding paling sederhana | Membuktikan model lebih baik dari tebakan sederhana | 8 |
| *Confusion matrix* | Tabel hasil prediksi vs kelas sebenarnya | Titik awal semua metrik klasifikasi | 7 |
| Akurasi | Proporsi prediksi yang benar | Kelas seimbang; menyesatkan bila kelas tidak seimbang | 7 |
| Presisi | Dari yang diprediksi positif, berapa yang benar | Ketika alarm palsu mahal | 7 |
| *Recall* | Dari yang benar-benar positif, berapa yang terdeteksi | Ketika kejadian yang terlewat mahal (gangguan, kerusakan) | 7 |
| F1-*score* | Rerata harmonik presisi dan *recall* | Menyeimbangkan presisi dan *recall*; macro-F1 untuk banyak kelas | 7, 8 |
| Positif palsu / negatif palsu | Alarm palsu / kejadian yang terlewat | Membahas biaya kesalahan di sistem nyata | 7, 9 |
| *Epoch* / *batch* | Satu putaran seluruh data latih / sebagian data per pembaruan | Pelatihan JST | 7 |
| *Transfer learning* | Menyesuaikan model terlatih untuk tugas baru | Data sedikit, tugas mirip | 10 |
| Kuantisasi | Mengurangi presisi bilangan pada model agar lebih kecil dan cepat | *Deploy* ke mikrokontroler | 11 |
| Latensi | Waktu dari masukan hingga keluaran model | Sistem waktu nyata dan perangkat tepi | 11 |
| *Reward* / *policy* | Sinyal imbalan / aturan memilih aksi | *Reinforcement learning* | 12 |
| Eksplorasi / eksploitasi | Mencoba aksi baru / memakai aksi terbaik yang diketahui | *Reinforcement learning* | 12 |
| *Prompt* | Instruksi masukan untuk LLM | Memakai LLM | 13 |
| Halusinasi | Keluaran LLM yang meyakinkan tetapi salah | Memverifikasi hasil LLM | 13 |
| *Explainability* | Kemampuan menjelaskan alasan keputusan model | Sistem kritis keselamatan | 14 |

## Lampiran B. Perkembangan AI 2016–2026 dan Kaitannya dengan Teknik Elektro

Bahan pertemuan 14; tonggak yang relevan juga disisipkan pada pertemuan terkait (benang merah T5).

| Tahun | Tonggak | Kaitan dengan proyek dan produk TE | Pertemuan terkait |
|---|---|---|:---:|
| 2016 | AlphaGo mengalahkan juara dunia Go (*deep learning* + RL) | Kebangkitan RL; kebutuhan GPU dan akselerator AI | 12 |
| 2017 | Arsitektur *transformer* | Dasar LLM dan model multimodal masa kini | 10, 13 |
| 2018–2019 | Model bahasa pralatih; gerakan TinyML dan pustaka ML untuk mikrokontroler | AI mulai berjalan di MCU berdaya rendah | 11 |
| 2020 | Model bahasa skala besar; AI untuk sains (prediksi struktur protein) | AI sebagai alat riset rekayasa | 13 |
| 2021 | Asisten pemrograman berbasis AI | AI membantu penulisan kode dan *firmware* | 13 |
| 2022 | Chatbot LLM publik; model generatif citra | AI generatif masuk ke alur kerja rekayasa | 13 |
| 2023 | LLM multimodal; model *open-weight*; SE Menkominfo No. 9/2023 tentang Etika Kecerdasan Artifisial | Etika dan tata kelola AI di Indonesia | 1, 14 |
| 2024 | NPU umum pada SoC ponsel dan PC; model bahasa kecil di perangkat | Desain chip dan sistem tertanam berorientasi AI | 11 |
| 2025 | Model penalaran dan agen AI; Buku Putih Peta Jalan Kecerdasan Artifisial Nasional diuji publik | Agen AI untuk tugas rekayasa; arah kebijakan AI nasional | 1, 13 |
| 2026 | Peta Jalan dan Etika AI Nasional diproses menjadi Perpres | Kerangka kebijakan bagi produk AI di Indonesia | 1, 14 |

Tonggak teknis ditulis secara umum; dosen memperbarui contoh produk dan kebijakan setiap tahun.
