from PIL import Image

CITRA1 = Image.open('citra1.png').convert('RGB')
CITRA2 = Image.open('watermark.png').convert('RGB')
PIXEL1 = CITRA1.load()
PIXEL2 = CITRA2.load()

lebar1, tinggi1 = CITRA1.size[0], CITRA1.size[1]
lebar2, tinggi2 = CITRA2.size[0], CITRA2.size[1]

p = 0.6     # 60% citra 1, 40% citra 2
posX = 25   # Posisi X watermark
posY = 50   # Posisi Y watermark

CITRAHASIL = Image.new(mode="RGB", size=(lebar1, tinggi1))
PIXELHASIL = CITRAHASIL.load()

for y in range(0, tinggi1):
    for x in range(0, lebar1):
        # Cek apakah koordinat berada di area tempel watermark (posX, posY)
        if posX <= x < posX + lebar2 and posY <= y < posY + tinggi2:
            wx = x - posX
            wy = y - posY
            r = round(p * PIXEL1[x, y][0] + (1 - p) * PIXEL2[wx, wy][0])
            g = round(p * PIXEL1[x, y][1] + (1 - p) * PIXEL2[wx, wy][1])
            b = round(p * PIXEL1[x, y][2] + (1 - p) * PIXEL2[wx, wy][2])

            if r < 0: r = 0
            if r > 255: r = 255
            if g < 0: g = 0
            if g > 255: g = 255
            if b < 0: b = 0
            if b > 255: b = 255

            PIXELHASIL[x, y] = (r, g, b)
        else:
            PIXELHASIL[x, y] = PIXEL1[x, y]

CITRAHASIL.save('hasil_blending_watermark.png')
CITRAHASIL.show()
