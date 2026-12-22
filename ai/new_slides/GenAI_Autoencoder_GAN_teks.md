# Generative AI: Autoencoder, VAE, GAN, dan Diffusion
**Versi teks (draf isi slide) · Kecerdasan Buatan (ABK3FAB3) · S1 Teknik Elektro, Telkom University**

> **Cara membaca draf ini.** Setiap blok = satu slide: **judul**, isi yang tampil di slide, *visual* (usulan gambar/diagram), dan **catatan** (untuk dosen, masuk speaker notes). Istilah teknis memakai bahasa Inggris; penjelasan dalam bahasa Indonesia. Setelah isi disetujui, draf ini dibangun menjadi .pptx dengan gaya yang sama dengan P08.
>
> **Sumber dasar:** `old_slides/P09-Deep Learning_AutoEncoder-WAC.pptx` (Willy Anugrah Cahyadi). Kode TensorFlow 1.x di slide lama (`tf.placeholder`, `tf.Session`) sudah tidak berjalan di Colab; praktikum diganti dengan Keras/PyTorch versi terkini.
>
> **Penempatan di RPS: belum diputuskan.** Rencana kurikulum tidak punya pertemuan khusus AI generatif. Opsi: (a) Bagian A (autoencoder) masuk pertemuan 9 sebagai metode deteksi anomali, sisanya jadi pembuka pertemuan 13 (LLM); (b) satu pertemuan sendiri dengan mengorbankan topik lain; (c) materi pengayaan. Lihat pertanyaan di akhir dokumen.

**Alur besar (±44 slide, ±150 menit)**

| Bagian | Isi | Slide |
|---|---|---|
| Pembuka | Tiga pertanyaan, posisi di alur kuliah | 1–3 |
| Studi kasus | Data gangguan motor yang langka | 4–6 |
| 0 | Apa itu AI generatif: diskriminatif vs generatif | 7–10 |
| A | Autoencoder: kompresi, rekonstruksi, deteksi anomali | 11–20 |
| B | Variational autoencoder (VAE): latent space yang rapi | 21–25 |
| C | GAN: pemalsu vs polisi | 26–34 |
| D | Diffusion dan LLM: generatif masa kini | 35–38 |
| E | Menilai model generatif dan "apakah perlu GenAI?" | 39–41 |
| F | Risiko dan etika | 42 |
| Penutup | Istilah kunci, ringkasan, refleksi, praktikum | 43–46 |

---

## PEMBUKA

### Slide 1 · Judul
**Generative AI: Autoencoder, VAE, GAN, dan Diffusion**
Kecerdasan Buatan (ABK3FAB3) · S1 Teknik Elektro, Telkom University
*Visual:* deretan sinyal getaran sintetis yang "dihasilkan" model, berdampingan dengan sinyal asli.
**Catatan:** Diadaptasi dari P09 Autoencoder (Willy Anugrah Cahyadi). Semua contoh memakai kasus motor yang sama dengan P08 agar mahasiswa tidak perlu memahami konteks baru.

### Slide 2 · Tiga pertanyaan hari ini
1. **Apa bedanya AI yang menilai dengan AI yang membuat?** (diskriminatif vs generatif)
2. **Bagaimana mesin bisa "membuat" data baru?** (autoencoder, VAE, GAN, diffusion)
3. **Kapan AI generatif berguna di teknik elektro, dan kapan berbahaya?**

### Slide 3 · Posisi di alur kuliah
P7 ANN → P8 ML klasik → P9 deteksi anomali → P10 CNN → **AI generatif** → P13 LLM
*Visual:* alur kotak seperti slide "Alur pertemuan" P08.
**Catatan:** Autoencoder memakai ANN (P7) dan konvolusi (P10). Deteksi anomali dengan autoencoder melanjutkan P9. LLM (P13) adalah model generatif untuk teks, jadi slide ini adalah jembatannya.

---

## STUDI KASUS

### Slide 4 · Masalah: data gangguan itu langka
Pabrik yang sama dengan P08: puluhan motor induksi dipantau sensor getaran.
- Data **motor normal**: melimpah, ribuan jam setiap hari.
- Data **motor rusak**: sangat sedikit. Motor jarang rusak, dan kalau rusak langsung diperbaiki.
- Akibatnya: classifier di P08 sulit dilatih untuk class yang hampir tidak punya contoh.
*Visual:* diagram batang: Normal 10.000 rekaman · Unbalance 40 · Bearing fault 12.
**Catatan:** Ini masalah nyata di predictive maintenance: class imbalance ekstrem. Tanyakan ke mahasiswa: "Apa yang bisa kita lakukan kalau contoh gangguan hanya 12?"

### Slide 5 · Dua cara AI generatif membantu
| Ide | Cara kerja | Model |
|---|---|---|
| **Belajar "normal" saja** | Model belajar seperti apa getaran normal. Sinyal yang tidak bisa ditiru dengan baik → curiga gangguan | Autoencoder (Bagian A) |
| **Membuat contoh gangguan tambahan** | Model belajar dari 12 contoh, lalu menghasilkan sinyal gangguan baru yang mirip untuk melatih classifier | VAE, GAN, diffusion (Bagian B–D) |
**Catatan:** Ide pertama tidak butuh data gangguan sama sekali. Ide kedua disebut **data augmentation** dengan data sintetis, dan harus diuji dengan hati-hati (Bagian E).

### Slide 6 · Generatif di sekitar kita
Bukan hanya ChatGPT:
- **Teks**: LLM menulis kode firmware, laporan (P13)
- **Citra**: membuat gambar dari teks; memperbesar resolusi foto (super-resolution)
- **Suara**: text-to-speech, penghilang derau pada headset
- **Sinyal dan desain TE**: data sensor sintetis, citra cacat PCB sintetis untuk inspeksi visual, usulan tata letak rangkaian
*Visual:* empat ikon dengan contoh.
**Catatan:** Hindari demo merek tertentu sebagai inti materi; fokus pada prinsip.

---

## BAGIAN 0 · APA ITU AI GENERATIF?

### Slide 7 · AI yang menilai vs AI yang membuat
| | **Diskriminatif** | **Generatif** |
|---|---|---|
| Pertanyaan | "Sinyal ini termasuk class apa?" | "Seperti apa sinyal dari class ini?" |
| Keluaran | Label atau angka | Data baru: sinyal, citra, teks |
| Analogi | **Juri lomba lukis**: menilai lukisan | **Pelukis**: membuat lukisan |
| Contoh di kuliah ini | Decision tree, random forest (P8), CNN classifier (P10) | Autoencoder, VAE, GAN, diffusion, LLM |
**Catatan:** Juri cukup tahu perbedaan antar-lukisan. Pelukis harus memahami seluruh ciri lukisan yang bagus, jadi tugasnya jauh lebih sulit.

### Slide 8 · "Belajar sebaran data": maksudnya apa?
- Bayangkan semua rekaman getaran motor normal sebagai titik-titik di sebuah ruang. Titik-titik itu **berkumpul** di daerah tertentu, tidak tersebar sembarangan.
- Model generatif belajar **di mana titik-titik itu biasanya berada** (sebaran data / data distribution).
- Kalau sudah tahu, model bisa **mengambil titik baru** dari daerah itu → data baru yang terlihat realistis.
*Visual:* awan titik 2D (feature RMS vs kurtosis dari P08) dengan kontur kepadatan; satu titik baru "diambil" dari dalam kontur.
**Catatan:** Istilah formal: model mempelajari p(x), peluang munculnya data x. Cukup sebutkan; tidak perlu diturunkan.

### Slide 9 · Contoh paling sederhana: sebaran normal
- Ukur RMS 1000 motor normal → rata-rata 0,8 mm/s, simpangan baku 0,2.
- "Model generatif" paling sederhana: `RMS_baru = 0,8 + 0,2 × angka acak normal`.
- Itu sudah model generatif! Ia bisa membuat nilai RMS baru yang masuk akal.
- Masalahnya: sinyal getaran berisi **4000 angka** yang saling berhubungan. Rumus sederhana tidak cukup → butuh neural network.
*Visual:* histogram RMS + kurva normal; tanda panah "ambil sampel".
**Catatan:** Slide ini menurunkan rasa takut: ide dasarnya sudah mahasiswa kenal sejak statistika.

### Slide 10 · Peta keluarga model generatif
| Tahun | Model | Ide inti | Bagian |
|---|---|---|---|
| 1980-an–2006 | Autoencoder | Kompres lalu bangun ulang | A |
| 2013 | VAE (Kingma & Welling) | Autoencoder dengan latent space berupa sebaran | B |
| 2014 | GAN (Goodfellow dkk.) | Dua jaringan bersaing | C |
| 2020 | Diffusion (DDPM, Ho dkk.) | Belajar menghapus derau sedikit demi sedikit | D |
| 2017–kini | Transformer / LLM | Menebak token berikutnya | D, P13 |
*Visual:* garis waktu.
**Catatan:** Tahun = publikasi kunci. Model citra dari teks yang populer sejak 2022 umumnya berbasis diffusion.

---

## BAGIAN A · AUTOENCODER

### Slide 11 · Bagian A · Autoencoder
Kompres, lalu bangun ulang.

### Slide 12 · Ide: memaksa jaringan meringkas
- **Autoencoder = encoder + decoder.**
- **Encoder**: memampatkan data masukan menjadi sedikit angka.
- **Decoder**: membangun ulang data asli dari sedikit angka itu.
- Target pelatihannya adalah **masukan itu sendiri**: keluaran harus semirip mungkin dengan masukan.
*Visual:* diagram jam pasir: 4000 titik sinyal → 16 angka → 4000 titik sinyal.
**Catatan:** Tidak butuh label! Ini contoh **self-supervised learning**: datanya sekaligus menjadi jawabannya.

### Slide 13 · Mengapa harus ada "leher botol" (bottleneck)?
- Kalau lapisan tengah sama besar dengan masukan, jaringan cukup **menyalin** angka. Tidak belajar apa-apa.
- Dengan bottleneck kecil, jaringan **terpaksa** menyimpan hanya ciri paling penting: amplitudo, frekuensi dominan, ada tidaknya impuls.
- Lapisan tengah disebut **latent space** (ruang laten); angka di sana disebut **latent code** atau **latent vector**.
*Visual:* dua diagram: tanpa bottleneck (lebar sama, panah "salin") vs dengan bottleneck.
**Catatan:** Analogi untuk mahasiswa: meringkas satu bab buku menjadi 5 poin. Agar 5 poin cukup untuk menjelaskan ulang bab itu, kita harus memilih poin paling penting. Hafalan kata per kata tidak muat.

### Slide 14 · Contoh angka: 4 angka → 2 angka → 4 angka
Sensor memberi 4 feature: `[RMS, kurtosis, arus, suhu] = [0,8 ; 3,0 ; 5,0 ; 45]`
1. Encoder meringkas menjadi 2 angka: `z = [0,3 ; −1,2]`
2. Decoder membangun ulang: `[0,82 ; 2,95 ; 5,02 ; 44,6]`
3. **Reconstruction error** (MSE) = rata-rata kuadrat selisih
   = [(0,02)² + (0,05)² + (0,02)² + (0,4)²] / 4 ≈ **0,041**
*Visual:* tabel tiga baris: masukan, latent code, hasil rekonstruksi; selisih diwarnai.
**Catatan:** Angka latent `z` tidak punya arti langsung bagi manusia; jaringan yang menentukan maknanya. Feature sebaiknya dinormalisasi dulu agar suhu (puluhan) tidak mendominasi error.

### Slide 15 · Cara melatih autoencoder
1. Masukkan data → encoder → latent → decoder → rekonstruksi
2. Hitung **loss** = reconstruction error (MSE untuk sinyal; binary cross-entropy untuk citra hitam-putih)
3. Backpropagation (P7) memperbarui bobot encoder **dan** decoder
4. Ulangi untuk banyak epoch sampai loss berhenti turun
*Visual:* loop pelatihan dengan kurva loss menurun.
**Catatan:** Sama persis dengan melatih ANN di P7, bedanya hanya target = masukan.

### Slide 16 · Kegunaan autoencoder
| Kegunaan | Cara | Contoh TE |
|---|---|---|
| **Kompresi** | Simpan/kirim latent code saja | Node IoT mengirim 16 angka, bukan 4000 |
| **Denoising** | Latih dengan masukan berderau, target bersih | Membersihkan sinyal sensor, citra kamera |
| **Feature extraction** | Pakai latent code sebagai feature untuk classifier/clustering | Feature otomatis untuk P8/P9 |
| **Deteksi anomali** | Rekonstruksi buruk = data tidak biasa | Motor rusak, paket jaringan aneh |
| **Generasi** | Ubah latent code → decoder | Terbatas; diperbaiki oleh VAE |
**Catatan:** Slide lama juga menyebut deepfake; dibahas di Bagian F.

### Slide 17 · Denoising autoencoder
- Saat latihan: masukan = sinyal **+ derau** (atau citra dengan sebagian piksel dihapus); target = sinyal **bersih**.
- Jaringan belajar memisahkan pola asli dari derau.
- Hasil: masukan berderau → keluaran bersih.
*Visual:* tiga baris (dari slide lama): asli · berderau · hasil rekonstruksi (digit MNIST atau sinyal getaran).
**Catatan:** Ingat istilah ini. Diffusion model (Bagian D) pada dasarnya adalah denoising yang diulang banyak kali.

### Slide 18 · Deteksi anomali: belajar normal saja
1. Latih autoencoder **hanya dengan data motor normal**.
2. Motor normal baru → mirip yang sudah dipelajari → **rekonstruksi bagus, error kecil**.
3. Motor rusak → pola belum pernah dilihat → **rekonstruksi buruk, error besar**.
4. Tetapkan **threshold**: error > threshold → alarm.
*Visual:* sinyal normal & rekonstruksinya (berimpit) vs sinyal bearing fault & rekonstruksinya (impuls hilang); di bawahnya histogram reconstruction error dua kelompok dengan garis threshold.
**Catatan:** Inilah jawaban untuk "data gangguan hanya 12": kita tidak butuh data gangguan untuk melatih, hanya untuk menguji dan memilih threshold.

### Slide 19 · Memilih threshold: ingat recall dan precision
Contoh: 1000 motor diuji, 20 di antaranya rusak.
| Threshold | Gangguan tertangkap (recall) | Alarm palsu | Precision |
|---|---|---|---|
| 0,05 (rendah) | 20 dari 20 = 100% | 60 | 20/80 = 25% |
| 0,10 | 18 dari 20 = 90% | 8 | 18/26 = 69% |
| 0,20 (tinggi) | 10 dari 20 = 50% | 1 | 10/11 = 91% |
- Threshold rendah: semua gangguan tertangkap, tetapi teknisi sering datang sia-sia.
- Threshold tinggi: jarang alarm palsu, tetapi banyak gangguan lolos.
**Catatan:** Menyambung P8 (recall/precision) dan P9 (kompromi alarm palsu). Pilihan threshold adalah keputusan rekayasa, bukan keputusan model.

### Slide 20 · Mengapa autoencoder biasa tidak bagus untuk membuat data baru
- Latent space autoencoder biasa **tidak teratur**: data latih menempati pulau-pulau terpisah, di antaranya kosong.
- Ambil titik acak di daerah kosong → decoder menghasilkan sampah.
- Kita butuh latent space yang **rapi dan rapat**, supaya titik mana pun menghasilkan data yang masuk akal → **VAE**.
*Visual:* latent space 2D: pulau-pulau titik; satu titik acak di daerah kosong → keluaran rusak.

---

## BAGIAN B · VARIATIONAL AUTOENCODER (VAE)

### Slide 21 · Bagian B · Variational autoencoder
Latent space yang rapi, sehingga bisa dipakai untuk membuat data baru.

### Slide 22 · Ide VAE: encoder memberi "daerah", bukan "titik"
- Autoencoder biasa: data → **satu titik** di latent space.
- VAE: data → **sebaran** (daerah kecil berbentuk lonceng) dengan **rata-rata μ** dan **simpangan baku σ**.
- Saat latihan, decoder menerima titik **acak** dari daerah itu → decoder terpaksa menghasilkan data bagus untuk seluruh daerah, bukan satu titik saja.
*Visual:* encoder → dua keluaran (μ, σ) → lingkaran kabur di latent space → titik acak → decoder.
**Catatan:** Teknik mengambil titik acak yang tetap bisa dilatih dengan backpropagation disebut **reparameterization trick**: z = μ + σ × ε, dengan ε acak normal. Cukup diperkenalkan namanya.

### Slide 23 · Loss VAE = rekonstruksi + kerapian
**Loss = reconstruction loss + KL divergence**
- **Reconstruction loss**: hasil harus mirip masukan (sama seperti autoencoder).
- **KL divergence**: semua daerah di latent space didorong agar dekat dengan sebaran normal standar (rata-rata 0, simpangan 1) → daerah-daerah saling berdempet, tidak ada lubang kosong.
- Dua tujuan ini saling tarik: terlalu rapi → hasil kabur; terlalu bebas → kembali seperti autoencoder biasa.
*Visual:* latent space autoencoder (pulau terpisah) vs VAE (awan rapat di sekitar titik nol).
**Catatan:** KL divergence = ukuran seberapa beda dua sebaran. Analogi: semua mahasiswa diminta duduk di sekitar meja dosen; tidak ada yang duduk terpencil di pojok.

### Slide 24 · Membuat data baru dengan VAE
1. Buang encoder.
2. Ambil angka acak dari sebaran normal standar: `z = [0,4 ; −0,9]`.
3. Masukkan ke decoder → data baru.
4. **Interpolasi**: geser z sedikit demi sedikit dari sinyal "normal" ke sinyal "unbalance" → sinyal berubah mulus di antaranya.
*Visual:* grid 5×5 hasil decoder dari latent 2D (digit MNIST atau bentuk sinyal), menunjukkan perubahan mulus.
**Catatan:** Interpolasi mulus adalah bukti latent space-nya rapi. Ini tidak bisa dilakukan dengan autoencoder biasa.

### Slide 25 · Kelebihan dan kekurangan VAE
| Kelebihan | Kekurangan |
|---|---|
| Latihan stabil (satu loss jelas) | Hasil cenderung **kabur** (blurry) |
| Latent space rapi, bisa diinterpolasi | Kalah tajam dibanding GAN dan diffusion |
| Bisa dipakai untuk generasi **dan** deteksi anomali | Pemilihan bobot KL perlu dicoba-coba |
**Catatan:** Kekaburan muncul karena loss MSE "merata-ratakan" banyak kemungkinan jawaban. GAN menyelesaikan ini dengan cara berbeda.

---

## BAGIAN C · GENERATIVE ADVERSARIAL NETWORK (GAN)

### Slide 26 · Bagian C · GAN
Dua jaringan yang saling bersaing.

### Slide 27 · Analogi: pemalsu uang vs polisi
- **Generator (G)** = pemalsu: membuat uang palsu dari bahan acak.
- **Discriminator (D)** = polisi: memeriksa uang, menebak asli atau palsu.
- Polisi makin jeli → pemalsu terpaksa makin teliti → polisi makin jeli lagi …
- Akhirnya uang palsu begitu mirip sehingga polisi hanya bisa menebak 50:50.
*Visual:* dua tokoh dengan panah bolak-balik "umpan balik".
**Catatan:** Adversarial = berlawanan. Generator **tidak pernah melihat** data asli secara langsung; ia hanya belajar dari "nilai" yang diberikan discriminator.

### Slide 28 · Arsitektur GAN
`noise z (mis. 100 angka acak)` → **Generator** → sinyal/citra palsu ↘
`data asli` ────────────────────────────────→ **Discriminator** → peluang "asli" (0–1)
- Discriminator = classifier biasa (P7/P10) dengan dua class: asli vs palsu.
- Generator = mirip decoder pada autoencoder: dari sedikit angka menjadi data lengkap.
*Visual:* diagram blok dengan dua jalur masuk ke discriminator.

### Slide 29 · Satu putaran latihan, langkah demi langkah
**Langkah 1, latih discriminator (generator dibekukan):**
- Beri 64 data asli (label 1) dan 64 data palsu dari G (label 0).
- Perbarui D agar makin pandai membedakan.

**Langkah 2, latih generator (discriminator dibekukan):**
- G membuat 64 data palsu, D menilainya.
- Perbarui G agar D menilai data palsu itu **"asli"**.

Ulangi ribuan kali.
*Visual:* dua panel berdampingan, bagian yang dibekukan diberi ikon gembok.
**Catatan:** Kunci pemahaman: generator dinilai oleh discriminator, bukan dibandingkan langsung dengan data asli. Karena itu hasil GAN tajam, tidak dirata-ratakan seperti VAE.

### Slide 30 · Contoh angka: skor discriminator selama latihan
| Tahap | D menilai data asli | D menilai data palsu | Artinya |
|---|---|---|---|
| Awal | 0,9 | 0,1 | G masih buruk; D mudah membedakan |
| Tengah | 0,8 | 0,4 | G membaik; D mulai ragu |
| Ideal (akhir) | 0,5 | 0,5 | D tidak bisa membedakan: palsu ≈ asli |
**Catatan:** Kondisi 0,5/0,5 adalah titik keseimbangan (equilibrium) secara teori. Dalam praktik jarang tercapai dengan rapi; itulah sebabnya GAN dikenal sulit dilatih.

### Slide 31 · Masalah khas GAN
- **Mode collapse**: generator menemukan satu "uang palsu" yang selalu lolos, lalu hanya membuat itu. Hasil bagus tetapi **tidak beragam**. (Contoh: hanya membuat sinyal unbalance, tidak pernah bearing fault.)
- **Latihan tidak stabil**: jika D terlalu kuat, G tidak mendapat umpan balik berguna; jika G terlalu kuat, D kacau. Loss naik-turun, tidak menurun mulus.
- **Sulit menilai kemajuan**: loss GAN tidak menunjukkan langsung seberapa bagus hasilnya.
*Visual:* grid hasil GAN yang semuanya identik (mode collapse) vs grid yang beragam.
**Catatan:** Mirip dua pengendali yang saling mengganggu: penyetelan learning rate kedua jaringan harus seimbang.

### Slide 32 · Varian GAN yang penting
| Varian | Gagasan | Contoh penggunaan |
|---|---|---|
| **DCGAN** (2015) | GAN dengan lapisan konvolusi (P10) | Citra kecil, dasar banyak GAN lain |
| **Conditional GAN** | Generator diberi label: "buatkan bearing fault" | Membuat data class tertentu untuk augmentasi |
| **pix2pix / CycleGAN** | Mengubah citra ke gaya lain | Sketsa → foto, siang → malam |
| **StyleGAN** (2019) | Kendali gaya bertingkat, sangat realistis | Wajah sintetis, dasar banyak deepfake |
| **SRGAN** | Memperbesar resolusi | Citra kamera murah → lebih tajam |
**Catatan:** Untuk kasus kita, **conditional GAN** paling relevan: kita bisa meminta jenis gangguan tertentu.

### Slide 33 · GAN untuk data gangguan motor
1. Latih conditional GAN dengan sinyal normal + 12 sinyal bearing fault.
2. Minta 500 sinyal bearing fault sintetis.
3. Latih classifier (P8) dengan data asli + sintetis.
4. **Uji hanya dengan data asli** yang disimpan sejak awal.
5. Bandingkan macro-F1 dengan classifier yang dilatih tanpa data sintetis.
**Catatan:** Peringatan: dari 12 contoh, GAN mudah mode collapse atau sekadar "menghafal" 12 sinyal itu. Data sintetis hanya berguna jika terbukti menaikkan skor di data asli (Bagian E).

### Slide 34 · Dari kampus kita: GAN di dalam chip FPGA
- LSI Design Contest 2026 (Okinawa): tim mahasiswa S1 Teknik Elektro Telkom University **"Pecinta Jukut"** menjadi **finalis** dan meraih **Fighting-Spirit Award**.
- Judul karya: *Quantized 16-bit 32×32 RGB GAN Generator on Low-end FPGA*.
- Gagasan TE: generator GAN tidak hanya berjalan di GPU; dengan **kuantisasi** (P11), generator bisa diimplementasikan sebagai rangkaian digital di FPGA murah.
*Visual:* diagram blok generator → FPGA (tanpa foto pribadi).
**Catatan:** Contoh langsung bahwa AI generatif adalah topik TE: arsitektur, presisi bilangan, dan sumber daya hardware. Hubungkan dengan peminatan sistem tertanam dan elektronika/IC.

---

## BAGIAN D · DIFFUSION DAN LLM: GENERATIF MASA KINI

### Slide 35 · Bagian D · Diffusion dan LLM
Model generatif yang dipakai di produk saat ini.

### Slide 36 · Diffusion: belajar menghapus derau sedikit demi sedikit
- **Proses maju** (tidak perlu dilatih): tambahkan derau sedikit demi sedikit ke citra/sinyal, ratusan langkah, sampai tinggal derau murni.
- **Proses mundur** (dilatih): jaringan belajar **menghapus sedikit derau** di setiap langkah. Ini adalah denoising autoencoder (slide 17) yang dipakai berulang.
- **Membuat data baru**: mulai dari derau acak → hapus derau langkah demi langkah → data baru.
*Visual:* deretan 6 gambar dari jelas → derau (panah maju), dan derau → jelas (panah mundur).
**Catatan:** Kelebihan: hasil sangat bagus dan beragam, latihan stabil. Kekurangan: **lambat**, karena butuh banyak langkah untuk satu hasil, sehingga berat untuk perangkat kecil.

### Slide 37 · Dari teks ke gambar
- Model diffusion bisa **dikondisikan** dengan teks: "foto PCB dengan solder bridge di dekat IC".
- Teks diubah menjadi vektor oleh model bahasa, lalu memandu proses penghapusan derau.
- Proses penghapusan derau sering dilakukan di **latent space** (dari autoencoder!), bukan di piksel langsung, agar lebih cepat. Inilah ide *latent diffusion*.
**Catatan:** Ketiga bagian tadi bersatu: autoencoder (kompresi ke latent) + diffusion (generasi) + model bahasa (kondisi teks).

### Slide 38 · LLM juga model generatif
- LLM (P13) membuat teks dengan **menebak token berikutnya** berulang kali, berdasarkan sebaran kata yang dipelajari dari data sangat besar.
- Sama seperti model generatif lain: ia menghasilkan keluaran yang **masuk akal secara statistik**, bukan yang pasti benar → bisa **berhalusinasi**.
- Pertemuan 13 membahas cara memakainya sebagai alat rekayasa dengan verifikasi.
**Catatan:** Jembatan ke P13. Kalimat kunci: "generatif = masuk akal, belum tentu benar".

---

## BAGIAN E · MENILAI MODEL GENERATIF

### Slide 39 · Perbandingan keluarga model generatif
| | Autoencoder | VAE | GAN | Diffusion |
|---|---|---|---|---|
| Kualitas hasil | Rendah (untuk generasi) | Sedang, kabur | Tajam | Sangat tajam |
| Keragaman | – | Baik | Rawan mode collapse | Sangat baik |
| Stabilitas latihan | Stabil | Stabil | Sulit | Stabil |
| Kecepatan menghasilkan | Cepat | Cepat | **Cepat (1 langkah)** | Lambat (banyak langkah) |
| Cocok di mikrokontroler/FPGA | Ya | Ya | Ya (generator saja) | Berat |
| Kegunaan utama di TE | Deteksi anomali, kompresi, denoising | Generasi + anomali | Data sintetis, super-resolution | Generasi kualitas tinggi |
**Catatan:** Tidak ada yang terbaik untuk semua. Pilihan bergantung pada kebutuhan sistem, sama seperti kartu penilaian AI.

### Slide 40 · Bagaimana menilai data sintetis?
Menilai classifier mudah (ada jawaban benar). Menilai generator lebih sulit:
- **Dilihat manusia**: realistis? Cepat tetapi subjektif.
- **FID (Fréchet Inception Distance)**: membandingkan statistik feature citra asli vs sintetis; makin kecil makin mirip. Umum untuk citra.
- **Train-on-synthetic, test-on-real (TSTR)**: latih classifier dengan data sintetis, uji dengan data asli. **Paling relevan untuk TE**: yang penting adalah apakah data sintetis membantu tugas sebenarnya.
- **Cek fisika**: apakah spektrum sinyal sintetis punya frekuensi yang benar (frekuensi putaran, frekuensi bearing)? Sinyal yang "terlihat mirip" bisa salah secara fisika.
*Visual:* spektrum sinyal asli vs sintetis; puncak frekuensi ditandai.

### Slide 41 · Kartu penilaian: apakah perlu AI generatif?
Sebelum melatih GAN untuk menambah data gangguan, coba dulu:
| Alternatif | Biaya | Kapan cukup |
|---|---|---|
| **Augmentasi klasik**: geser waktu, ubah amplitudo, tambah derau | Sangat murah | Sering sudah cukup untuk sinyal |
| **Simulasi fisika**: model matematis bearing fault | Butuh pemahaman fisika | Fisika gangguan sudah dikenal |
| **Deteksi anomali** (autoencoder, belajar normal saja) | Murah, tanpa data gangguan | Cukup tahu "ada yang tidak normal" |
| **GAN / VAE / diffusion** | Mahal, sulit divalidasi | Pola rumit, alternatif lain gagal |
**Catatan:** Sama dengan P8: aturan sederhana atau metode murah dulu, AI yang kompleks hanya jika terbukti lebih baik.

---

## BAGIAN F · RISIKO DAN ETIKA

### Slide 42 · Sisi gelap: deepfake dan risiko lain
| Risiko | Contoh | Penanganan |
|---|---|---|
| **Deepfake** | Wajah/suara palsu untuk penipuan | Verifikasi lewat jalur lain; watermark dan deteksi konten sintetis |
| **Halusinasi** | Data atau teks "masuk akal" tetapi salah | Selalu verifikasi dengan data asli dan fisika |
| **Hak cipta & privasi** | Model dilatih dengan data orang lain tanpa izin | Pakai data yang jelas lisensinya |
| **Data sintetis menyesatkan** | Classifier tampak bagus karena diuji dengan data sintetis | Uji hanya dengan data asli |
| **Energi** | Melatih model generatif besar butuh daya listrik besar | Pilih model sesuai kebutuhan |
- Indonesia: SE Menkominfo No. 9/2023 tentang Etika Kecerdasan Artifisial; peta jalan AI nasional sedang diproses menuju Perpres.
**Catatan:** Slide lama P09 membahas cara kerja deepfake dengan autoencoder (encoder bersama, dua decoder). Boleh ditampilkan sebagai ilustrasi mekanisme, tanpa langkah praktis membuatnya. Periksa status regulasi terbaru sebelum mengajar.

---

## PENUTUP

### Slide 43 · Istilah kunci
| Istilah | Arti singkat |
|---|---|
| Generative model | Model yang belajar sebaran data dan bisa membuat data baru |
| Discriminative model | Model yang menilai/mengklasifikasi data |
| Autoencoder | Encoder + decoder; belajar meringkas lalu membangun ulang |
| Encoder / decoder | Pemampat / pembangun ulang |
| Latent space / latent code | Ruang ringkasan di tengah / angka ringkasan satu data |
| Bottleneck | Lapisan sempit yang memaksa jaringan meringkas |
| Reconstruction error | Selisih antara masukan dan hasil rekonstruksi |
| Self-supervised learning | Belajar tanpa label; data menjadi targetnya sendiri |
| VAE | Autoencoder dengan latent space berupa sebaran yang rapi |
| KL divergence | Ukuran beda dua sebaran; menjaga latent space VAE tetap rapi |
| GAN | Generator dan discriminator yang dilatih saling bersaing |
| Generator / discriminator | Pembuat data palsu / penilai asli-palsu |
| Mode collapse | GAN hanya menghasilkan sedikit variasi |
| Diffusion model | Membuat data dengan menghapus derau langkah demi langkah |
| Data augmentation | Menambah data latih dengan variasi atau data sintetis |
| TSTR | Train on synthetic, test on real |

### Slide 44 · Ringkasan
1. **Generatif ≠ diskriminatif**: model generatif belajar seperti apa datanya, bukan hanya class-nya.
2. **Autoencoder** meringkas lalu membangun ulang; reconstruction error berguna untuk **deteksi anomali** tanpa data gangguan.
3. **VAE** merapikan latent space agar bisa membuat data baru; **GAN** membuat hasil tajam lewat persaingan; **diffusion** membuat hasil terbaik dengan menghapus derau bertahap, tetapi lambat.
4. Data sintetis hanya berharga jika **terbukti membantu di data asli**, dan selalu tanyakan dulu: apakah metode yang lebih murah sudah cukup?

### Slide 45 · Refleksi metakognitif (tidak dinilai)
- **Autoencoder dan cara kita belajar**: kalau Anda bisa menjelaskan ulang satu bab hanya dari 5 poin ringkasan, Anda benar-benar paham (bottleneck). Kalau harus membaca ulang kata per kata, Anda baru menghafal.
- **GAN dan umpan balik**: pemalsu jadi pandai karena polisinya jeli. Siapa "discriminator" yang membuat Anda berkembang: dosen, teman, soal latihan yang sulit?
- Ingat: ini metafora untuk berpikir tentang cara belajar; algoritma tidak bekerja seperti otak manusia.

### Slide 46 · Praktikum dan pengayaan
**Usulan praktikum (Google Colab, Keras/PyTorch):**
1. Autoencoder untuk deteksi anomali pada sinyal getaran sintetis (melanjutkan Lab 6): latih dengan data normal, pilih threshold dengan kurva precision–recall.
2. VAE kecil dengan latent 2D pada MNIST: tampilkan grid interpolasi.
3. (Opsional) GAN kecil pada sinyal 1D atau MNIST; amati mode collapse.

**Pengayaan (tidak dinilai):** latent diffusion dan model teks-ke-citra; GAN/autoencoder di FPGA dan NPU; model generatif untuk desain rangkaian dan antena; deteksi dan watermark konten sintetis.

---

## Pertanyaan untuk dosen sebelum dibangun menjadi .pptx

1. **Penempatan di RPS**: opsi (a) pecah ke P9 dan P13, (b) pertemuan sendiri, atau (c) pengayaan? Jika (b), topik mana yang dikurangi? Keputusan ini perlu dicatat di `revising_ai_telu.md`.
2. **Kedalaman matematika**: draf ini berhenti di nama (reparameterization trick, KL divergence, FID) tanpa rumus lengkap. Perlu rumus loss GAN (minimax) dan KL untuk VAE?
3. **Contoh visual**: cukup sinyal getaran + MNIST, atau perlu citra (wajah sintetis, cacat PCB)? Citra wajah sintetis aman dibuat sendiri; foto deepfake orang nyata tidak dipakai.
4. **Slide 34 (tim LSI)**: boleh menyebut nama tim? Nama mahasiswa tidak dicantumkan di draf ini.
5. **Bahasa**: Indonesia dengan istilah Inggris seperti P08, lalu dibuat juga versi Inggris penuh?
