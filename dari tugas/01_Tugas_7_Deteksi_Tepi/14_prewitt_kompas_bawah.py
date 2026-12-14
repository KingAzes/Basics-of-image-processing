from PIL import Image

CITRA = Image.open('citra_biner_uji.png').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

# Modifikasi Operator Prewitt Kompas 4 Arah — Bawah (Selatan)
kernel = [
    [-1, -1, -1],
    [ 0,  0,  0],
    [ 1,  1,  1]
]

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapGray[y + 1][x + 1] = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)

for x in range(0, lebar):
    bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
    bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]
for y in range(0, tinggi + 2):
    bitmapGray[y][0] = bitmapGray[y][1]
    bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

for y in range(0, tinggi):
    for x in range(0, lebar):
        temp = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                temp += bitmapGray[y + j + 1][x + i + 1] * kernel[j + 1][i + 1]
        if temp < 0: temp = 0
        if temp > 255: temp = 255
        PIXELHASIL[x, y] = (temp, temp, temp)

CITRAHASIL.save('hasil_prewitt_bawah.png')
CITRAHASIL.show()
