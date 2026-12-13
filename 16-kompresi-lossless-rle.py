from PIL import Image

CITRA = Image.open('duapanah.png')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

bitmapGray = [[0 for _ in range(lebar)] for _ in range(tinggi)]
for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapGray[y][x] = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)

# --- PROSES KOMPRESI LOSSLESS RLE ---
# Menyimpan pasangan [jumlah_berurutan, nilai_piksel] (maks 255 per run = 2 byte per pasangan)
dataRLE = []
nilaiSekarang = bitmapGray[0][0]
jumlah = 0

for y in range(0, tinggi):
    for x in range(0, lebar):
        nilai = bitmapGray[y][x]
        if nilai == nilaiSekarang and jumlah < 255:
            jumlah = jumlah + 1
        else:
            dataRLE.append(jumlah)
            dataRLE.append(nilaiSekarang)
            nilaiSekarang = nilai
            jumlah = 1

dataRLE.append(jumlah)
dataRLE.append(nilaiSekarang)

ukuranAsli = lebar * tinggi  # 1 byte per piksel grayscale
ukuranKompresi = len(dataRLE)
rasio = (ukuranKompresi / ukuranAsli) * 100

print("Ukuran Asli (byte)     :", ukuranAsli)
print("Ukuran Kompresi RLE (B):", ukuranKompresi)
print("Rasio Kompresi         :", round(rasio, 2), "%")

# --- PROSES DEKOMPRESI RLE ---
CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

posisi = 0
for i in range(0, len(dataRLE), 2):
    jml = dataRLE[i]
    val = dataRLE[i + 1]
    for _ in range(jml):
        y = posisi // lebar
        x = posisi % lebar
        PIXELHASIL[x, y] = (val, val, val)
        posisi = posisi + 1

CITRAHASIL.save('hasilrle.png')
CITRAHASIL.show()