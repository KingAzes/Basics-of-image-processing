from PIL import Image

CITRA = Image.open('citra_biner_uji.png').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

CITRA_H = Image.new(mode="RGB", size=(lebar, tinggi))
PIXEL_H = CITRA_H.load()

CITRA_V = Image.new(mode="RGB", size=(lebar, tinggi))
PIXEL_V = CITRA_V.load()

# Operator Deteksi Garis Horizontal & Vertikal (PB7)
kernelH = [
    [-1, -1, -1],
    [ 2,  2,  2],
    [-1, -1, -1]
]

kernelV = [
    [-1, 2, -1],
    [-1, 2, -1],
    [-1, 2, -1]
]

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapGray[y + 1][x + 1] = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)

# Replikasi piksel tepi
for x in range(0, lebar):
    bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
    bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]
for y in range(0, tinggi + 2):
    bitmapGray[y][0] = bitmapGray[y][1]
    bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

# Proses Filtering
for y in range(0, tinggi):
    for x in range(0, lebar):
        tempH = 0
        tempV = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                tempH += bitmapGray[y + j + 1][x + i + 1] * kernelH[j + 1][i + 1]
                tempV += bitmapGray[y + j + 1][x + i + 1] * kernelV[j + 1][i + 1]

        if tempH < 0: tempH = 0
        if tempH > 255: tempH = 255
        if tempV < 0: tempV = 0
        if tempV > 255: tempV = 255

        PIXEL_H[x, y] = (tempH, tempH, tempH)
        PIXEL_V[x, y] = (tempV, tempV, tempV)

CITRA_H.save('hasil_garis_horizontal.png')
CITRA_V.save('hasil_garis_vertikal.png')
CITRA_H.show()
CITRA_V.show()
