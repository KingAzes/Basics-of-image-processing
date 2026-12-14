from PIL import Image

CITRA = Image.open('hasil_stego_red_green.bmp').convert('RGB')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

bitmapR = [[0 for _ in range(lebar)] for _ in range(tinggi)]
bitmapG = [[0 for _ in range(lebar)] for _ in range(tinggi)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        bitmapR[y][x] = PIXEL[x, y][0]
        bitmapG[y][x] = PIXEL[x, y][1]

pesan = ""
temp = 0
hitungBit = 0
urutanKarakter = 1  # Dimulai dari karakter ke-1 (Ganjil -> Red)
selesai = False

for y in range(0, tinggi):
    for x in range(0, lebar):
        if urutanKarakter % 2 != 0:
            bit = bitmapR[y][x] & 0x1
        else:
            bit = bitmapG[y][x] & 0x1

        temp = (temp << 1) | bit
        hitungBit += 1

        if hitungBit == 8:
            if temp == 0:
                selesai = True
                break
            pesan += chr(temp)
            temp = 0
            hitungBit = 0
            urutanKarakter += 1
            if pesan.endswith("###"):
                pesan = pesan[:-3]
                selesai = True
                break
    if selesai:
        break

print("Pesan tersembunyi (Red-Green):", pesan)
