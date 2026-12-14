from PIL import Image

CITRA = Image.open('penguin.jpg').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

# Contoh Kernel Konvolusi 3x3 (Sharpening / Penajaman)
# Untuk Low-Pass / Blur, ganti semua elemen menjadi 1/9
kernel = [
    [ 0, -1,  0],
    [-1,  5, -1],
    [ 0, -1,  0]
]

bitmapR = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapG = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapB = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]

# Salin piksel citra ke array ber-padding
for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y + 1][x + 1] = PIXEL[x, y][0]
        bitmapG[y + 1][x + 1] = PIXEL[x, y][1]
        bitmapB[y + 1][x + 1] = PIXEL[x, y][2]

# Isi piksel tepi (replikasi baris dan kolom)
for x in range(0, lebar):
    bitmapR[0][x + 1] = bitmapR[1][x + 1]
    bitmapG[0][x + 1] = bitmapG[1][x + 1]
    bitmapB[0][x + 1] = bitmapB[1][x + 1]

    bitmapR[tinggi + 1][x + 1] = bitmapR[tinggi][x + 1]
    bitmapG[tinggi + 1][x + 1] = bitmapG[tinggi][x + 1]
    bitmapB[tinggi + 1][x + 1] = bitmapB[tinggi][x + 1]

for y in range(0, tinggi + 2):
    bitmapR[y][0] = bitmapR[y][1]
    bitmapG[y][0] = bitmapG[y][1]
    bitmapB[y][0] = bitmapB[y][1]

    bitmapR[y][lebar + 1] = bitmapR[y][lebar]
    bitmapG[y][lebar + 1] = bitmapG[y][lebar]
    bitmapB[y][lebar + 1] = bitmapB[y][lebar]

# Proses Konvolusi (indeks kernel dibalik: [1 - j][1 - i])
for y in range(0, tinggi):
    for x in range(0, lebar):
        tempR = 0
        tempG = 0
        tempB = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                tempR += bitmapR[y + j + 1][x + i + 1] * kernel[1 - j][1 - i]
                tempG += bitmapG[y + j + 1][x + i + 1] * kernel[1 - j][1 - i]
                tempB += bitmapB[y + j + 1][x + i + 1] * kernel[1 - j][1 - i]

        tempR = round(tempR)
        tempG = round(tempG)
        tempB = round(tempB)

        # Clipping 0..255
        if tempR < 0: tempR = 0
        if tempR > 255: tempR = 255
        if tempG < 0: tempG = 0
        if tempG > 255: tempG = 255
        if tempB < 0: tempB = 0
        if tempB > 255: tempB = 255

        PIXELHASIL[x, y] = (tempR, tempG, tempB)

CITRAHASIL.save('hasilkonvolusi.png')
CITRAHASIL.show()