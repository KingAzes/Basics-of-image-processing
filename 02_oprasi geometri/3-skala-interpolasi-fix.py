from PIL import Image

CITRA = Image.open('penguin.jpg')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

Sx = 3
Sy = 3

CITRAHASIL = Image.new(mode="RGB", size=(lebar * Sx, tinggi * Sy))
PIXELHASIL = CITRAHASIL.load()

bitmapR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapG = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapB = [[0 for _ in range(lebar)] for _ in range(tinggi)]

hasilR = [[0 for _ in range(lebar * Sx)] for _ in range(tinggi * Sy)]
hasilG = [[0 for _ in range(lebar * Sx)] for _ in range(tinggi * Sy)]
hasilB = [[0 for _ in range(lebar * Sx)] for _ in range(tinggi * Sy)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y][x] = PIXEL[x, y][0]
        bitmapG[y][x] = PIXEL[x, y][1]
        bitmapB[y][x] = PIXEL[x, y][2]

# Interpolasi arah horisontal
for y in range(0, tinggi):
    for x in range(0, lebar - 1):
        jarakR = (bitmapR[y][x + 1] - bitmapR[y][x]) / Sx
        jarakG = (bitmapG[y][x + 1] - bitmapG[y][x]) / Sx
        jarakB = (bitmapB[y][x + 1] - bitmapB[y][x]) / Sx
        for i in range(0, Sx):
            hasilR[y * Sy][x * Sx + i] = round(bitmapR[y][x] + jarakR * i)
            hasilG[y * Sy][x * Sx + i] = round(bitmapG[y][x] + jarakG * i)
            hasilB[y * Sy][x * Sx + i] = round(bitmapB[y][x] + jarakB * i)
    # Isi kolom terakhir agar tidak tersisa tepi kosong
    for i in range(0, Sx):
        hasilR[y * Sy][(lebar - 1) * Sx + i] = bitmapR[y][lebar - 1]
        hasilG[y * Sy][(lebar - 1) * Sx + i] = bitmapG[y][lebar - 1]
        hasilB[y * Sy][(lebar - 1) * Sx + i] = bitmapB[y][lebar - 1]

# Interpolasi arah vertikal (diperbaiki: baris berikutnya dikurangi baris saat ini)
for y in range(0, tinggi - 1):
    for x in range(0, lebar * Sx):
        jarakR = (hasilR[(y + 1) * Sy][x] - hasilR[y * Sy][x]) / Sy
        jarakG = (hasilG[(y + 1) * Sy][x] - hasilG[y * Sy][x]) / Sy
        jarakB = (hasilB[(y + 1) * Sy][x] - hasilB[y * Sy][x]) / Sy
        for i in range(0, Sy):
            tempR = round(hasilR[y * Sy][x] + jarakR * i)
            tempG = round(hasilG[y * Sy][x] + jarakG * i)
            tempB = round(hasilB[y * Sy][x] + jarakB * i)
            if tempR < 0: tempR = 0
            if tempR > 255: tempR = 255
            if tempG < 0: tempG = 0
            if tempG > 255: tempG = 255
            if tempB < 0: tempB = 0
            if tempB > 255: tempB = 255
            hasilR[y * Sy + i][x] = tempR
            hasilG[y * Sy + i][x] = tempG
            hasilB[y * Sy + i][x] = tempB

# Isi baris paling bawah agar tidak kosong
for x in range(0, lebar * Sx):
    for i in range(1, Sy):
        hasilR[(tinggi - 1) * Sy + i][x] = hasilR[(tinggi - 1) * Sy][x]
        hasilG[(tinggi - 1) * Sy + i][x] = hasilG[(tinggi - 1) * Sy][x]
        hasilB[(tinggi - 1) * Sy + i][x] = hasilB[(tinggi - 1) * Sy][x]

for y in range(0, tinggi * Sy):
    for x in range(0, lebar * Sx):
        PIXELHASIL[x, y] = (hasilR[y][x], hasilG[y][x], hasilB[y][x])

CITRAHASIL.save('hasilskalainterpolasi.png')
CITRAHASIL.show()