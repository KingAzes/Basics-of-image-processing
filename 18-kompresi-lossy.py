from PIL import Image

CITRA = Image.open('penguin.jpg')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

ukuranBlok = 2  # Tiap blok 2x2 piksel (12 byte RGB) dipadatkan menjadi 1 byte

bitmapR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapG = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapB = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y][x] = PIXEL[x, y][0]
        bitmapG[y][x] = PIXEL[x, y][1]
        bitmapB[y][x] = PIXEL[x, y][2]

# --- PROSES KOMPRESI LOSSY (BLOCK AVERAGING + KUANTISASI 3-3-2 BIT) ---
dataLossy = []

for by in range(0, tinggi, ukuranBlok):
    for bx in range(0, lebar, ukuranBlok):
        totR = 0
        totG = 0
        totB = 0
        hitung = 0

        for j in range(0, ukuranBlok):
            if by + j < tinggi:
                for i in range(0, ukuranBlok):
                    if bx + i < lebar:
                        totR = totR + bitmapR[by + j][bx + i]
                        totG = totG + bitmapG[by + j][bx + i]
                        totB = totB + bitmapB[by + j][bx + i]
                        hitung = hitung + 1

        rataR = totR // hitung
        rataG = totG // hitung
        rataB = totB // hitung

        # Kuantisasi 24-bit -> 8-bit: 3 bit R, 3 bit G, 2 bit B
        r3 = (rataR >> 5) & 7
        g3 = (rataG >> 5) & 7
        b2 = (rataB >> 6) & 3
        byteKode = (r3 << 5) | (g3 << 2) | b2
        dataLossy.append(byteKode)

ukuranAsli = lebar * tinggi * 3  # 3 byte (R,G,B) per piksel
ukuranKompresi = len(dataLossy)
rasio = (ukuranKompresi / ukuranAsli) * 100

print("Ukuran Asli (byte)      :", ukuranAsli)
print("Ukuran Lossy (byte)     :", ukuranKompresi)
print("Rasio Kompresi          :", round(rasio, 2), "%")

# --- PROSES DEKOMPRESI LOSSY ---
CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

idx = 0
for by in range(0, tinggi, ukuranBlok):
    for bx in range(0, lebar, ukuranBlok):
        kode = dataLossy[idx]
        idx = idx + 1

        # Kembalikan nilai 3-3-2 bit ke rentang 0..255
        r = (((kode >> 5) & 7) << 5) + 16
        g = (((kode >> 2) & 7) << 5) + 16
        b = ((kode & 3) << 6) + 32

        for j in range(0, ukuranBlok):
            if by + j < tinggi:
                for i in range(0, ukuranBlok):
                    if bx + i < lebar:
                        PIXELHASIL[bx + i, by + j] = (r, g, b)

CITRAHASIL.save('hasillossy.png')
CITRAHASIL.show()