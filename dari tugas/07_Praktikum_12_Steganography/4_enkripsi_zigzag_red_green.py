from PIL import Image

CITRA = Image.open('Praporo.jpg').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

kata = input("Masukkan teks (contoh: Keren): ") + "###"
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

# Uraikan tiap karakter ke pasangan (channel, bit)
stream = []
for i in range(0, panjang):
    # Urutan ke-1 (i=0 -> ganjil) masuk Red, urutan ke-2 (i=1 -> genap) masuk Green
    kanal = 'R' if (i + 1) % 2 != 0 else 'G'
    temp = ord(kata[i])
    for j in range(0, 8):
        bit = (temp >> (8 - j - 1)) & 0x1
        stream.append((kanal, bit))

for y in range(0, tinggi):
    for x in range(0, lebar):
        posisi = y * lebar + x
        nilaiR = bitmapR[y][x]
        nilaiG = bitmapG[y][x]
        nilaiB = bitmapB[y][x]

        if posisi < len(stream):
            kanal, bit = stream[posisi]
            if kanal == 'R':
                nilaiR = (nilaiR & 0xFE) | bit
            else:
                nilaiG = (nilaiG & 0xFE) | bit

        PIXELHASIL[x, y] = (nilaiR, nilaiG, nilaiB)

CITRAHASIL.save('hasil_stego_red_green.bmp')
print("Enkripsi selang-seling Red-Green selesai -> hasil_stego_red_green.bmp")
