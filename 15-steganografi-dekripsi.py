from PIL import Image

CITRA = Image.open('hasilstego.png')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

bitmapB = [[0 for _ in range(lebar)] for _ in range(tinggi)]
for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapB[y][x] = PIXEL[x, y][2]

pesan = ""
temp = 0
hitungBit = 0
selesai = False

# Baca LSB tiap piksel dan rangkai per 8 bit menjadi karakter
for y in range(0, tinggi):
    for x in range(0, lebar):
        temp = temp << 1
        temp = temp | (bitmapB[y][x] & 0x1)
        hitungBit = hitungBit + 1

        if hitungBit == 8:
            if temp == 0:  # Ketemu 00000000 -> akhir pesan
                selesai = True
                break
            pesan = pesan + chr(temp)
            temp = 0
            hitungBit = 0
    if selesai:
        break

print("Pesan hasil dekripsi:", pesan)