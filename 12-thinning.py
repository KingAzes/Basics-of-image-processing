from PIL import Image

CITRA = Image.open('duapanah.png')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapBiner = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        gray = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)
        bitmapBiner[y][x] = 0 if gray < 127 else 1

# SE Horizontal untuk menipiskan lebar objek
SE_H = [
    [None, None, None],
    [1,    1,    1],
    [None, None, None]
]

# SE Vertikal untuk menipiskan penghubung vertikal & memperbaiki tinggi
SE_V = [
    [None, 1, None],
    [None, 1, None],
    [None, 1, None]
]

n = 1

# 1. Erosi Horizontal (Thinning horizontal)
for k in range(n):
    for y in range(0, tinggi):
        for x in range(0, lebar):
            bitmapGray[y + 1][x + 1] = bitmapBiner[y][x]
    for x in range(0, lebar):
        bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
        bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]
    for y in range(0, tinggi + 2):
        bitmapGray[y][0] = bitmapGray[y][1]
        bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

    for y in range(0, tinggi):
        for x in range(0, lebar):
            tempbiner = True
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if SE_H[1 + j][1 + i] is not None:
                        tempbiner = tempbiner and (bitmapGray[y + j + 1][x + i + 1] == SE_H[1 + j][1 + i])
            bitmapBiner[y][x] = 1 if tempbiner else 0

# 2. Erosi Vertikal (Menipiskan bagian penghubung vertikal)
for k in range(n):
    for y in range(0, tinggi):
        for x in range(0, lebar):
            bitmapGray[y + 1][x + 1] = bitmapBiner[y][x]
    for x in range(0, lebar):
        bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
        bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]
    for y in range(0, tinggi + 2):
        bitmapGray[y][0] = bitmapGray[y][1]
        bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

    for y in range(0, tinggi):
        for x in range(0, lebar):
            tempbiner = True
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if SE_V[1 + j][1 + i] is not None:
                        tempbiner = tempbiner and (bitmapGray[y + j + 1][x + i + 1] == SE_V[1 + j][1 + i])
            bitmapBiner[y][x] = 1 if tempbiner else 0

# 3. Dilasi Vertikal (Perbaikan tinggi citra pasca thinning)
for k in range(n):
    for y in range(0, tinggi):
        for x in range(0, lebar):
            bitmapGray[y + 1][x + 1] = bitmapBiner[y][x]
    for x in range(0, lebar):
        bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
        bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]
    for y in range(0, tinggi + 2):
        bitmapGray[y][0] = bitmapGray[y][1]
        bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

    for y in range(0, tinggi):
        for x in range(0, lebar):
            tempbiner = False
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if SE_V[1 + j][1 + i] is not None:
                        tempbiner = tempbiner or (bitmapGray[y + j + 1][x + i + 1] == SE_V[1 + j][1 + i])
            bitmapBiner[y][x] = 1 if tempbiner else 0

for y in range(0, tinggi):
    for x in range(0, lebar):
        temp = bitmapBiner[y][x]
        PIXELHASIL[x, y] = (temp * 255, temp * 255, temp * 255)

CITRAHASIL.save('hasilthinning.png')
CITRAHASIL.show()