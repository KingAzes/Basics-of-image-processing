1. Translasi
Fungsi: Memindahkan posisi setiap piksel secara linier sejauh Tx (horizontal) dan Ty (vertikal) ke bitmap baru (x' = x + Tx, y' = y + Ty)

2. Rotasi
Fungsi: Memutar citra sebesar sudut derajat terhadap titik sumbu (pivot point di tengah citra) menggunakan rumus matriks komposit rotasi. Nilai sin dan cos dihitung manual memakai deret Taylor (tanpa import math), serta menggunakan pemetaan balik (backward mapping) agar tidak muncul titik hitam berlubang akibat pembulatan koordinat.

3. Skala interpolasi fix
Fungsi: Versi perbaikan dari skala-interpolasi.py untuk memperbesar citra sebesar Sx dan Sy sekaligus mengisi celah kosong secara halus dengan interpolasi linier horizontal lalu vertikal, termasuk pengisian tepi kanan/bawah dan clipping 0–255.

4. Skala perkecil
Fungsi: Memperkecil resolusi citra sebesar faktor K (misal 2 berarti menjadi setengah ukuran) dengan menggabungkan blok piksel K x K menjadi satu piksel menggunakan metode nilai rata-rata.

5. Aritmatika
Fungsi: Melakukan operasi aritmatika piksel per piksel pada dua citra berukuran sama (penjumlahan, pengurangan, perkalian, atau pembagian) per kanal RGB, lengkap dengan penanganan pembagian dengan nol dan clipping 0–255.

6. Logika himpunan
Fungsi: Melakukan operasi logika (AND, OR, XOR, XNOR, NOT, dan BITSHIFT) pada dua citra yang dibinerisasi (objek = 1, background = 0). Operasi OR menghasilkan gabungan (UNION) dan AND menghasilkan irisan (INTERSECTION) objek biner.

7. Image blending
Fungsi: Mencampurkan dua buah citra berdasarkan bobot persentase p menggunakan rumus O(x, y) = p * u1(x, y) + (1 - p) * u2(x, y) (misal 60% citra pertama dan 40% citra kedua).

8. Erosi
Fungsi: Mengikis piksel tepi objek pada citra biner menggunakan Structuring Element (SE) 3×3 yang mendukung simbol 0, 1, dan None (don't care). Piksel tetap bernilai objek (1) hanya jika seluruh elemen SE yang bukan don't care cocok dengan piksel citra.

9. Dilasi
Fungsi: Melebarkan/menebalkan objek pada citra biner menggunakan Structuring Element (SE) 3×3 (mendukung don't care None). Piksel akan diubah menjadi objek (1) jika minimal satu elemen aktif pada SE mengenai piksel objek.

10 Opening fix
Fungsi: Versi perbaikan dari Opening.py untuk menghilangkan derau titik putih kecil/rumbai di luar objek dan memisahkan objek yang menempel tipis melalui Erosi $n$ kali lalu Dilasi $n$ kali, dengan penulisan PIXELHASIL yang dipindahkan ke bagian paling akhir.

11 Closing fix
Fungsi: Versi rapi dari Closing.py untuk menutup celah/lubang hitam di dalam objek serta menggabungkan bagian objek yang terputus tipis melalui Dilasi $n$ kali lalu Erosi $n$ kali.

12. Thinning
Fungsi: Menipiskan struktur objek secara terarah menggunakan kombinasi SE Erosi horizontal (merampingkan lebar objek) dan SE Erosi vertikal (menipiskan penghubung vertikal), diikuti dilasi vertikal untuk mengembalikan tinggi objek pasca thinning.

13. Widening
Fungsi: Melebarkan objek secara horizontal tanpa menambah tinggi objek menggunakan operasi dilasi dengan Structuring Element horizontal [1, 1, 1].

14. Steganografi enkripsi
Fungsi: Menyisipkan pesan teks (plainteks) ke bit paling belakang (Least Significant Bit / LSB) kanal Biru (bitmapB) menggunakan operator bitwise >>, & 0xFE, dan |, lalu menutupnya dengan 8 piksel ber-LSB 0 (00000000) sebagai penanda akhir pesan. Wajib disimpan dalam format .png agar kompresi tidak merusak bit LSB.

15. Steganografi dekripsi
Fungsi: Membaca kembali pesan rahasia dari citra stego dengan mengambil bit terakhir (& 0x1) setiap piksel kanal Biru, menggesernya ke kiri (<< 1), dan menggabungkannya (|) tiap 8 piksel menjadi karakter hingga bertemu byte penutup 00000000.

16. Kompresi lossless rle
Fungsi: Melakukan kompresi lossless (error-free) menggunakan Run-Length Encoding (RLE) pada citra grayscale dengan mengodekan deret piksel yang sama berurutan menjadi pasangan (jumlah, nilai_piksel), mendekompresinya kembali persis sama dengan aslinya, dan menghitung Rasio Kompresi (HasilKompresi / CitraAsli) * 100%.

17. Kompresi lossless huffman
Fungsi: Melakukan kompresi lossless dengan Huffman Encoding secara manual (menghitung frekuensi kemunculan tiap derajat keabuan, membangun pohon Huffman tanpa library tambahan, membuat kode bit pendek untuk nilai yang sering muncul), mendekompresi kembali ke citra utuh, dan menghitung rasio kompresi dalam bit.

18. Kompresi lossy
Fungsi: Melakukan kompresi lossy dengan merata-ratakan piksel per blok ukuranBlok x ukuranBlok lalu mengkuantisasi warna 24-bit RGB menjadi 8-bit (3 bit R, 3 bit G, 2 bit B = 1 byte per blok). Sebagian detail hilang namun tetap dapat ditolerir mata manusia dengan rasio kompresi jauh lebih kecil dibanding lossless.