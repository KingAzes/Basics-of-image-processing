from PIL import Image

CITRA1 = Image.open('citra1.png').convert('RGB')
CITRA2 = Image.open('citra2.png').convert('RGB')
PIXEL1 = CITRA1.load()
PIXEL2 = CITRA2.load()

lebar = CITRA1.size[0] if CITRA1.size[0] < CITRA2.size[0] else CITRA2.size[0]
tinggi = CITRA1.size[1] if CITRA1.size[1] < CITRA2.size[1] else CITRA2.size[1]

biner1 = [[0 for _ in range(lebar)] for _ in range(tinggi)]
biner2 = [[0 for _ in range(lebar)] for _ in range(tinggi)]

# Binerisasi kedua citra (0 dan 1)
for y in range(0, tinggi):
    for x in range(0, lebar):
        gray1 = round((PIXEL1[x, y][0] + PIXEL1[x, y][1] + PIXEL1[x, y][2]) / 3)
        gray2 = round((PIXEL2[x, y][0] + PIXEL2[x, y][1] + PIXEL2[x, y][2]) / 3)
        biner1[y][x] = 0 if gray1 < 127 else 1
        biner2[y][x] = 0 if gray2 < 127 else 1

daftar_operasi = [
    'penjumlahan',
    'perkalian',
    'pengurangan',
    'pengurangan_absolut',
    'AND',
    'OR',
    'XOR'
]

for op in daftar_operasi:
    CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
    PIXELHASIL = CITRAHASIL.load()

    for y in range(0, tinggi):
        for x in range(0, lebar):
            u1 = biner1[y][x]
            u2 = biner2[y][x]

            if op == 'penjumlahan':
                temp = u1 + u2
                if temp > 1: temp = 1
            elif op == 'perkalian':
                temp = u1 * u2
            elif op == 'pengurangan':
                temp = u1 - u2
                if temp < 0: temp = 0
            elif op == 'pengurangan_absolut':
                temp = u1 - u2 if u1 >= u2 else u2 - u1
            elif op == 'AND':
                temp = u1 & u2
            elif op == 'OR':
                temp = u1 | u2
            elif op == 'XOR':
                temp = u1 ^ u2

            PIXELHASIL[x, y] = (temp * 255, temp * 255, temp * 255)

    CITRAHASIL.save(f'hasil_{op}.png')
    CITRAHASIL.show()
