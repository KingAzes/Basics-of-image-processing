from PIL import Image

CITRA = Image.open('penguin.jpg').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

# Kernel Operator Sobel (untuk Prewitt, ganti angka 2 dan -2 menjadi 1 dan -1)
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

bitmapGray = [[0 for _ in range(lebar + 2)] for _ in range(tinggi + 2)]

# Konversi ke Grayscale
for y in range(0, tinggi):
    for x in range(0, lebar):
        r, g, b = PIXEL[x, y][0], PIXEL[x, y][1], PIXEL[x, y][2]
        bitmapGray[y + 1][x + 1] = round((r + g + b) / 3)

# Isi piksel tepi (replikasi baris dan kolom)
for x in range(0, lebar):
    bitmapGray[0][x + 1] = bitmapGray[1][x + 1]
    bitmapGray[tinggi + 1][x + 1] = bitmapGray[tinggi][x + 1]

for y in range(0, tinggi + 2):
    bitmapGray[y][0] = bitmapGray[y][1]
    bitmapGray[y][lebar + 1] = bitmapGray[y][lebar]

# Proses Deteksi Tepi dua arah (Gx dan Gy)
for y in range(0, tinggi):
    for x in range(0, lebar):
        gx = 0
        gy = 0
        for i in range(-1, 2):
            for j in range(-1, 2):
                gx += bitmapGray[y + j + 1][x + i + 1] * kernelX[1 - j][1 - i]
                gy += bitmapGray[y + j + 1][x + i + 1] * kernelY[1 - j][1 - i]

        # Magnitudo gradien
        tempGray = round((gx ** 2 + gy ** 2) ** 0.5)

        if tempGray > 255:
            tempGray = 255

        PIXELHASIL[x, y] = (tempGray, tempGray, tempGray)

CITRAHASIL.save('hasildeteksitepi.png')
CITRAHASIL.show()