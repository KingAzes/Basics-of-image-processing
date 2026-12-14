from PIL import Image

CITRA = Image.open('dippin.jpg').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

kata = input("Masukkan pesan untuk disembunyikan di channel Blue: ") + "###"
panjang = len(kata)

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

bitmapR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapG = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapB = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y][x] = PIXEL[x, y][0]
        bitmapG[y][x] = PIXEL[x, y][1]
        bitmapB[y][x] = PIXEL[x, y][2]

# Uraikan tiap karakter ke array bit b[]
b = [0 for _ in range(panjang * 8)]
for i in range(0, panjang):
    temp = ord(kata[i])
    for j in range(0, 8):
        b[i * 8 + j] = (temp >> (8 - j - 1)) & 0x1

# Sisipkan bit pesan pada LSB kanal Biru
for y in range(0, tinggi):
    for x in range(0, lebar):
        posisi = y * lebar + x
        if posisi < panjang * 8:
            nilaiB = (bitmapB[y][x] & 0xFE) | b[posisi]
        elif posisi < (panjang + 1) * 8:
            nilaiB = bitmapB[y][x] & 0xFE
        else:
            nilaiB = bitmapB[y][x]

        PIXELHASIL[x, y] = (bitmapR[y][x], bitmapG[y][x], nilaiB)

CITRAHASIL.save('hasil_stego_blue.bmp')
print("Enkripsi channel Blue selesai -> hasil_stego_blue.bmp")
