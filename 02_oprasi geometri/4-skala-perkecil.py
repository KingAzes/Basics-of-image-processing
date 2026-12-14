from PIL import Image

CITRA = Image.open('penguin.jpg')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]
CITRA.show()

K = 2  # Faktor pengecilan (2 = ukuran menjadi 1/2)
lebarBaru = lebar // K
tinggiBaru = tinggi // K

CITRAHASIL = Image.new(mode="RGB", size=(lebarBaru, tinggiBaru))
PIXELHASIL = CITRAHASIL.load()

bitmapR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapG = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapB = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y][x] = PIXEL[x, y][0]
        bitmapG[y][x] = PIXEL[x, y][1]
        bitmapB[y][x] = PIXEL[x, y][2]

# Penggabungan blok K x K piksel menggunakan nilai rata-rata
for y in range(0, tinggiBaru):
    for x in range(0, lebarBaru):
        totalR = 0
        totalG = 0
        totalB = 0
        for j in range(0, K):
            for i in range(0, K):
                totalR = totalR + bitmapR[y * K + j][x * K + i]
                totalG = totalG + bitmapG[y * K + j][x * K + i]
                totalB = totalB + bitmapB[y * K + j][x * K + i]
        rataR = round(totalR / (K * K))
        rataG = round(totalG / (K * K))
        rataB = round(totalB / (K * K))
        PIXELHASIL[x, y] = (rataR, rataG, rataB)

CITRAHASIL.save('hasilskalaperkecil.png')
CITRAHASIL.show()