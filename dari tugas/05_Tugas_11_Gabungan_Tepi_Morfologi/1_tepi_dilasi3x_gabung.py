from PIL import Image

CITRA1 = Image.open('BnW.png').convert('RGB')
CITRA2 = Image.open('Mons.png').convert('RGB')

lebar = CITRA2.size[0]
tinggi = CITRA2.size[1]
CITRA1 = CITRA1.resize((lebar, tinggi))

PIXEL1 = CITRA1.load()
PIXEL2 = CITRA2.load()

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

# Kernel Deteksi Tepi Sobel
kernelX = [
    [-1, 0, 1],
    [-2, 0, 2],
    [-1, 0, 1]
]

kernelY = [
    [-1, -2, -1],
    [ 0,  0,  0],
    [ 1,  2,  1]
]

# Kernel Morfologi Dilasi (Penebalan) 3x3
kernelDilasi = [
    [1, 1, 1],
    [1, 1, 1],
    [1, 1, 1]
]

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapBiner = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
bitmapBiner1 = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapGray[y + 1][x + 1] = round((PIXEL2[x, y][0] + PIXEL2[x, y][1] + PIXEL2[x, y][2]) / 3)
        gray1 = round((PIXEL1[x, y][0] + PIXEL1[x, y][1] + PIXEL1[x, y][2]) / 3)
        bitmapBiner1[y + 1][x + 1] = 1 if gray1 >= 128 else 0

# Isi piksel tepi Gambar 2
for x in range(0, lebar):
    bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
    bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]
for y in range(0, tinggi + 2):
    bitmapGray[y][0] = bitmapGray[y][1]
    bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

# 1. Proses Deteksi Tepi pada Gambar 2
for y in range(0, tinggi):
    for x in range(0, lebar):
        tempGrayX = 0
        tempGrayY = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                tempGrayX += bitmapGray[y + j + 1][x + i + 1] * kernelX[1 - j][1 - i]
                tempGrayY += bitmapGray[y + j + 1][x + i + 1] * kernelY[1 - j][1 - i]

        tempGray = round((tempGrayX ** 2 + tempGrayY ** 2) ** 0.5)
        if tempGray > 255:
            tempGray = 255

        bitmapBiner[y + 1][x + 1] = 1 if tempGray > 50 else 0

# 2. Proses Penebalan (Dilasi) sebanyak 3 kali
for ulang in range(3):
    bitmapTemp = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]
    for y in range(0, tinggi):
        for x in range(0, lebar):
            tebal = 0
            for i in range(-1, 2):
                for j in range(-1, 2):
                    if kernelDilasi[j + 1][i + 1] == 1 and bitmapBiner[y + j + 1][x + i + 1] == 1:
                        tebal = 1
            bitmapTemp[y + 1][x + 1] = tebal

    for y in range(0, tinggi):
        for x in range(0, lebar):
            bitmapBiner[y + 1][x + 1] = bitmapTemp[y + 1][x + 1]

# 3. Penggabungan Gambar 1 dan Hasil Penebalan Tepi menggunakan XOR
for y in range(0, tinggi):
    for x in range(0, lebar):
        gabung = bitmapBiner1[y + 1][x + 1] ^ bitmapBiner[y + 1][x + 1]
        if gabung == 1:
            PIXELHASIL[x, y] = (255, 255, 255)
        else:
            PIXELHASIL[x, y] = (0, 0, 0)

CITRAHASIL.save('hasil_gabungan.png')
CITRAHASIL.show()
