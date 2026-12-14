from PIL import Image

CITRA = Image.open('penguin.jpg')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

sudut = 45
Tx = lebar / 2.0   # Xpivot
Ty = tinggi / 2.0  # Ypivot

# Hitung radian, sin, dan cos manual (deret Taylor, tanpa library math)
pi = 3.141592653589793
sudutNorm = sudut % 360
if sudutNorm > 180:
    sudutNorm = sudutNorm - 360
rad = sudutNorm * pi / 180.0

sinT = 0.0
sukuSin = rad
for n in range(1, 15):
    sinT = sinT + sukuSin
    sukuSin = -sukuSin * rad * rad / ((2 * n) * (2 * n + 1))

cosT = 0.0
sukuCos = 1.0
for n in range(1, 15):
    cosT = cosT + sukuCos
    sukuCos = -sukuCos * rad * rad / ((2 * n - 1) * (2 * n))

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

bitmapR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapG = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapB = [[0 for _ in range(lebar)] for _ in range(tinggi)]

hasilR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
hasilG = [[0 for _ in range(lebar)] for _ in range(tinggi)]
hasilB = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y][x] = PIXEL[x, y][0]
        bitmapG[y][x] = PIXEL[x, y][1]
        bitmapB[y][x] = PIXEL[x, y][2]

# Proses Rotasi Pivot Point (pemetaan balik agar hasil tidak bolong)
for y in range(0, tinggi):
    for x in range(0, lebar):
        xAsal = round(x * cosT + y * sinT + Tx * (1 - cosT) - Ty * sinT)
        yAsal = round(-x * sinT + y * cosT + Ty * (1 - cosT) + Tx * sinT)
        if 0 <= xAsal < lebar and 0 <= yAsal < tinggi:
            hasilR[y][x] = bitmapR[yAsal][xAsal]
            hasilG[y][x] = bitmapG[yAsal][xAsal]
            hasilB[y][x] = bitmapB[yAsal][xAsal]

for y in range(0, tinggi):
    for x in range(0, lebar):
        PIXELHASIL[x, y] = (hasilR[y][x], hasilG[y][x], hasilB[y][x])

CITRAHASIL.save('hasilrotasi.png')
CITRAHASIL.show()