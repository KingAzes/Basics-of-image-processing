from PIL import Image

CITRA1 = Image.open('citra1.png')
CITRA2 = Image.open('citra2.png')
PIXEL1 = CITRA1.load()
PIXEL2 = CITRA2.load()

lebar = CITRA1.size[0] if CITRA1.size[0] < CITRA2.size[0] else CITRA2.size[0]
tinggi = CITRA1.size[1] if CITRA1.size[1] < CITRA2.size[1] else CITRA2.size[1]

# Pilihan operasi: 'AND' (Intersection), 'OR' (Union), 'XOR', 'XNOR', 'NOT', 'SHIFT_KANAN'
operasi = 'OR'

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

biner1 = [[0 for _ in range(lebar)] for _ in range(tinggi)]
biner2 = [[0 for _ in range(lebar)] for _ in range(tinggi)]

# Konversi kedua citra menjadi biner (0 = background, 1 = objek)
for y in range(0, tinggi):
    for x in range(0, lebar):
        gray1 = round((PIXEL1[x, y][0] + PIXEL1[x, y][1] + PIXEL1[x, y][2]) / 3)
        gray2 = round((PIXEL2[x, y][0] + PIXEL2[x, y][1] + PIXEL2[x, y][2]) / 3)
        biner1[y][x] = 0 if gray1 < 127 else 1
        biner2[y][x] = 0 if gray2 < 127 else 1

for y in range(0, tinggi):
    for x in range(0, lebar):
        if operasi == 'SHIFT_KANAN':
            # Bitshift langsung pada intensitas RGB citra 1
            r = PIXEL1[x, y][0] >> 1
            g = PIXEL1[x, y][1] >> 1
            b = PIXEL1[x, y][2] >> 1
            PIXELHASIL[x, y] = (r, g, b)
        else:
            u1 = biner1[y][x]
            u2 = biner2[y][x]
            if operasi == 'AND':
                temp = u1 & u2
            elif operasi == 'OR':
                temp = u1 | u2
            elif operasi == 'XOR':
                temp = u1 ^ u2
            elif operasi == 'XNOR':
                temp = 1 - (u1 ^ u2)
            elif operasi == 'NOT':
                temp = 1 - u1
            PIXELHASIL[x, y] = (temp * 255, temp * 255, temp * 255)

CITRAHASIL.save('hasillogika.png')
CITRAHASIL.show()