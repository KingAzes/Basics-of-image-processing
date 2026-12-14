from PIL import Image

CITRA = Image.open('Virus.png').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

n_dilasi = int(input("Masukkan jumlah iterasi dilasi: "))
n_erosi = int(input("Masukkan jumlah iterasi erosi: "))

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapBiner = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        gray = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)
        bitmapBiner[y][x] = 0 if gray < 127 else 1

SE = [
    [1, 1, 1],
    [1, 1, 1],
    [1, 1, 1]
]

# 1. Dilasi n_dilasi kali
for k in range(n_dilasi):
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
                    if SE[1 + j][1 + i] is not None:
                        tempbiner = tempbiner or (bitmapGray[y + j + 1][x + i + 1] == SE[1 + j][1 + i])
            bitmapBiner[y][x] = 1 if tempbiner else 0

# 2. Erosi n_erosi kali
for k in range(n_erosi):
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
                    if SE[1 + j][1 + i] is not None:
                        tempbiner = tempbiner and (bitmapGray[y + j + 1][x + i + 1] == SE[1 + j][1 + i])
            bitmapBiner[y][x] = 1 if tempbiner else 0

for y in range(0, tinggi):
    for x in range(0, lebar):
        temp = bitmapBiner[y][x]
        PIXELHASIL[x, y] = (temp * 255, temp * 255, temp * 255)

CITRAHASIL.save('hasil_closing_manual.png')
CITRAHASIL.show()
