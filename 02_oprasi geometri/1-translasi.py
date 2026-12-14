from PIL import Image

CITRA = Image.open('penguin.jpg')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

Tx = 50
Ty = 30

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

# Proses Translasi: Hasil[x + Tx, y + Ty] = Asal[x, y]
for y in range(0, tinggi):
    for x in range(0, lebar):
        xBaru = x + Tx
        yBaru = y + Ty
        if 0 <= xBaru < lebar and 0 <= yBaru < tinggi:
            hasilR[yBaru][xBaru] = bitmapR[y][x]
            hasilG[yBaru][xBaru] = bitmapG[y][x]
            hasilB[yBaru][xBaru] = bitmapB[y][x]

for y in range(0, tinggi):
    for x in range(0, lebar):
        PIXELHASIL[x, y] = (hasilR[y][x], hasilG[y][x], hasilB[y][x])

CITRAHASIL.save('hasiltranslasi.png')
CITRAHASIL.show()