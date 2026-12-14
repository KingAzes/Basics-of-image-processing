from PIL import Image

CITRA = Image.open('penguin.jpg').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

# =====================================================================
# PENGATURAN FILTER (Ubah bagian ini sesuai kebutuhan)
# Pilihan jenis_deteksi:
#   'titik'
#   'garis_horisontal'
#   'garis_vertikal'
#   'garis_diagonal_kiri'   (arah \ : kiri atas ke kanan bawah)
#   'garis_diagonal_kanan'  (arah / : kanan atas ke kiri bawah)
#   'semua_garis'           (gabungan 4 arah garis sekaligus)
#
# Pilihan mode_polaritas:
#   'tinggi_ke_rendah' -> pusat positif (8 atau 2), objek terang di latar gelap
#   'rendah_ke_tinggi' -> pusat negatif (-8 atau -2), objek gelap di latar terang
# =====================================================================
jenis_deteksi = 'garis_horisontal'
mode_polaritas = 'tinggi_ke_rendah'
threshold = 0  # Isi 0 untuk tampilan gradien biasa, atau misal 127 untuk hasil biner tajam

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

# Daftar Kernel 3x3 sesuai materi PB7 (mode tinggi ke rendah)
KERNELS = {
    'titik': [
        [-1, -1, -1],
        [-1,  8, -1],
        [-1, -1, -1]
    ],
    'garis_horisontal': [
        [-1, -1, -1],
        [ 2,  2,  2],
        [-1, -1, -1]
    ],
    'garis_vertikal': [
        [-1,  2, -1],
        [-1,  2, -1],
        [-1,  2, -1]
    ],
    'garis_diagonal_kiri': [
        [ 2, -1, -1],
        [-1,  2, -1],
        [-1, -1,  2]
    ],
    'garis_diagonal_kanan': [
        [-1, -1,  2],
        [-1,  2, -1],
        [ 2, -1, -1]
    ]
}

# Fungsi bantu untuk membalik tanda kernel jika mode 'rendah_ke_tinggi' dipilih
def ambil_kernel(nama):
    k = KERNELS[nama]
    if mode_polaritas == 'rendah_ke_tinggi':
        return [[-nilai for nilai in baris] for baris in k]
    return k

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]

# Konversi citra ke Grayscale
for y in range(0, tinggi):
    for x in range(0, lebar):
        r, g, b = PIXEL[x, y][0], PIXEL[x, y][1], PIXEL[x, y][2]
        bitmapGray[y + 1][x + 1] = round((r + g + b) / 3)

# Isi piksel tepi (replikasi baris dan kolom)
for x in range(0, lebar):
    bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
    bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]

for y in range(0, tinggi + 2):
    bitmapGray[y][0] = bitmapGray[y][1]
    bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

# Siapkan daftar kernel yang akan dijalankan
if jenis_deteksi == 'semua_garis':
    daftar_kernel = [
        ambil_kernel('garis_horisontal'),
        ambil_kernel('garis_vertikal'),
        ambil_kernel('garis_diagonal_kiri'),
        ambil_kernel('garis_diagonal_kanan')
    ]
else:
    daftar_kernel = [ambil_kernel(jenis_deteksi)]

# Proses Filtering Spasial
for y in range(0, tinggi):
    for x in range(0, lebar):
        respon_maks = 0
        for kernel in daftar_kernel:
            total = 0
            for i in range(-1, 2):
                for j in range(-1, 2):
                    total += bitmapGray[y + j + 1][x + i + 1] * kernel[1 + j][1 + i]
            if total > respon_maks:
                respon_maks = total

        # Clipping 0..255
        if respon_maks < 0:
            respon_maks = 0
        if respon_maks > 255:
            respon_maks = 255

        # Terapkan threshold jika diatur > 0
        if threshold > 0:
            respon_maks = 255 if respon_maks >= threshold else 0

        PIXELHASIL[x, y] = (respon_maks, respon_maks, respon_maks)

nama_output = f"hasil_{jenis_deteksi}_{mode_polaritas}.png"
CITRAHASIL.save(nama_output)
CITRAHASIL.show()