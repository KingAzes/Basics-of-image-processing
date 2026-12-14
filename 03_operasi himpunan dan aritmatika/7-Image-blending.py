from PIL import Image

CITRA1 = Image.open('citra1.png')
CITRA2 = Image.open('citra2.png')
PIXEL1 = CITRA1.load()
PIXEL2 = CITRA2.load()

lebar = CITRA1.size[0] if CITRA1.size[0] < CITRA2.size[0] else CITRA2.size[0]
tinggi = CITRA1.size[1] if CITRA1.size[1] < CITRA2.size[1] else CITRA2.size[1]

p = 0.6  # 60% citra 1, 40% citra 2

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

for y in range(0, tinggi):
    for x in range(0, lebar):
        r = round(p * PIXEL1[x, y][0] + (1 - p) * PIXEL2[x, y][0])
        g = round(p * PIXEL1[x, y][1] + (1 - p) * PIXEL2[x, y][1])
        b = round(p * PIXEL1[x, y][2] + (1 - p) * PIXEL2[x, y][2])

        if r < 0: r = 0
        if r > 255: r = 255
        if g < 0: g = 0
        if g > 255: g = 255
        if b < 0: b = 0
        if b > 255: b = 255

        PIXELHASIL[x, y] = (r, g, b)

CITRAHASIL.save('hasilblending.png')
CITRAHASIL.show()