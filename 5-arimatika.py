from PIL import Image

CITRA1 = Image.open('citra1.png')
CITRA2 = Image.open('citra2.png')
PIXEL1 = CITRA1.load()
PIXEL2 = CITRA2.load()

lebar = CITRA1.size[0] if CITRA1.size[0] < CITRA2.size[0] else CITRA2.size[0]
tinggi = CITRA1.size[1] if CITRA1.size[1] < CITRA2.size[1] else CITRA2.size[1]

# Pilihan operasi: 'tambah', 'kurang', 'kali', 'bagi'
operasi = 'tambah'

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

for y in range(0, tinggi):
    for x in range(0, lebar):
        r1, g1, b1 = PIXEL1[x, y][0], PIXEL1[x, y][1], PIXEL1[x, y][2]
        r2, g2, b2 = PIXEL2[x, y][0], PIXEL2[x, y][1], PIXEL2[x, y][2]

        if operasi == 'tambah':
            r = r1 + r2
            g = g1 + g2
            b = b1 + b2
        elif operasi == 'kurang':
            r = r1 - r2
            g = g1 - g2
            b = b1 - b2
        elif operasi == 'kali':
            r = (r1 * r2) // 255
            g = (g1 * g2) // 255
            b = (b1 * b2) // 255
        elif operasi == 'bagi':
            # Hindari divide by zero (jika pembagi 0, beri nilai 255/1)
            r = (r1 * 255) // r2 if r2 != 0 else 255
            g = (g1 * 255) // g2 if g2 != 0 else 255
            b = (b1 * 255) // b2 if b2 != 0 else 255

        # Clipping 0..255
        if r < 0: r = 0
        if r > 255: r = 255
        if g < 0: g = 0
        if g > 255: g = 255
        if b < 0: b = 0
        if b > 255: b = 255

        PIXELHASIL[x, y] = (r, g, b)

CITRAHASIL.save('hasilaritmatika.png')
CITRAHASIL.show()