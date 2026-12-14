from PIL import Image

CITRA = Image.open('penguin.jpg').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

# Pilihan operasi: 'erosi', 'dilasi', 'opening', 'closing', 'gradien'
operasi = 'gradien'
n = 1

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

SE = [
    [1, 1, 1],
    [1, 1, 1],
    [1, 1, 1]
]

bitmapPad = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapGray = [[0 for _ in range(lebar)] for _ in range(tinggi)]
hasilDilasi = [[0 for _ in range(lebar)] for _ in range(tinggi)]
hasilErosi = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapGray[y][x] = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)
        hasilDilasi[y][x] = bitmapGray[y][x]
        hasilErosi[y][x] = bitmapGray[y][x]

# Erosi Grayscale (nilai minimum pada ketetanggaan SE)
if operasi in ['erosi', 'opening', 'gradien']:
    for k in range(n):
        for y in range(0, tinggi):
            for x in range(0, lebar):
                bitmapPad[y + 1][x + 1] = hasilErosi[y][x]
        for x in range(0, lebar):
            bitmapPad[0][x + 1] = bitmapPad[1][x + 1]
            bitmapPad[tinggi + 1][x + 1] = bitmapPad[tinggi][x + 1]
        for y in range(0, tinggi + 2):
            bitmapPad[y][0] = bitmapPad[y][1]
            bitmapPad[y][lebar + 1] = bitmapPad[y][lebar]

        for y in range(0, tinggi):
            for x in range(0, lebar):
                nilaiMin = 255
                for i in range(-1, 2):
                    for j in range(-1, 2):
                        if SE[1 + j][1 + i] == 1:
                            if bitmapPad[y + j + 1][x + i + 1] < nilaiMin:
                                nilaiMin = bitmapPad[y + j + 1][x + i + 1]
                hasilErosi[y][x] = nilaiMin

# Dilasi Grayscale (nilai maksimum pada ketetanggaan SE)
if operasi in ['dilasi', 'closing', 'gradien']:
    for k in range(n):
        for y in range(0, tinggi):
            for x in range(0, lebar):
                bitmapPad[y + 1][x + 1] = hasilDilasi[y][x]
        for x in range(0, lebar):
            bitmapPad[0][x + 1] = bitmapPad[1][x + 1]
            bitmapPad[tinggi + 1][x + 1] = bitmapPad[tinggi][x + 1]
        for y in range(0, tinggi + 2):
            bitmapPad[y][0] = bitmapPad[y][1]
            bitmapPad[y][lebar + 1] = bitmapPad[y][lebar]

        for y in range(0, tinggi):
            for x in range(0, lebar):
                nilaiMax = 0
                for i in range(-1, 2):
                    for j in range(-1, 2):
                        if SE[1 + j][1 + i] == 1:
                            if bitmapPad[y + j + 1][x + i + 1] > nilaiMax:
                                nilaiMax = bitmapPad[y + j + 1][x + i + 1]
                hasilDilasi[y][x] = nilaiMax

# Lanjutan untuk Opening (Dilasi setelah Erosi) dan Closing (Erosi setelah Dilasi)
if operasi == 'opening':
    bitmapGray = [row[:] for row in hasilErosi]
    for k in range(n):
        for y in range(0, tinggi):
            for x in range(0, lebar):
                bitmapPad[y + 1][x + 1] = bitmapGray[y][x]
        for x in range(0, lebar):
            bitmapPad[0][x + 1] = bitmapPad[1][x + 1]
            bitmapPad[tinggi + 1][x + 1] = bitmapPad[tinggi][x + 1]
        for y in range(0, tinggi + 2):
            bitmapPad[y][0] = bitmapPad[y][1]
            bitmapPad[y][lebar + 1] = bitmapPad[y][lebar]

        for y in range(0, tinggi):
            for x in range(0, lebar):
                nilaiMax = 0
                for i in range(-1, 2):
                    for j in range(-1, 2):
                        if SE[1 + j][1 + i] == 1:
                            if bitmapPad[y + j + 1][x + i + 1] > nilaiMax:
                                nilaiMax = bitmapPad[y + j + 1][x + i + 1]
                bitmapGray[y][x] = nilaiMax

elif operasi == 'closing':
    bitmapGray = [row[:] for row in hasilDilasi]
    for k in range(n):
        for y in range(0, tinggi):
            for x in range(0, lebar):
                bitmapPad[y + 1][x + 1] = bitmapGray[y][x]
        for x in range(0, lebar):
            bitmapPad[0][x + 1] = bitmapPad[1][x + 1]
            bitmapPad[tinggi + 1][x + 1] = bitmapPad[tinggi][x + 1]
        for y in range(0, tinggi + 2):
            bitmapPad[y][0] = bitmapPad[y][1]
            bitmapPad[y][lebar + 1] = bitmapPad[y][lebar]

        for y in range(0, tinggi):
            for x in range(0, lebar):
                nilaiMin = 255
                for i in range(-1, 2):
                    for j in range(-1, 2):
                        if SE[1 + j][1 + i] == 1:
                            if bitmapPad[y + j + 1][x + i + 1] < nilaiMin:
                                nilaiMin = bitmapPad[y + j + 1][x + i + 1]
                bitmapGray[y][x] = nilaiMin

elif operasi == 'erosi':
    bitmapGray = hasilErosi
elif operasi == 'dilasi':
    bitmapGray = hasilDilasi
elif operasi == 'gradien':
    for y in range(0, tinggi):
        for x in range(0, lebar):
            selisih = hasilDilasi[y][x] - hasilErosi[y][x]
            bitmapGray[y][x] = 0 if selisih < 0 else selisih

for y in range(0, tinggi):
    for x in range(0, lebar):
        val = bitmapGray[y][x]
        PIXELHASIL[x, y] = (val, val, val)

CITRAHASIL.save('hasilmorfologigray.png')
CITRAHASIL.show()