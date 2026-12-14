from PIL import Image

CITRA = Image.open('hasil_stego_blue.bmp').convert('RGB')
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

for y in range(0, tinggi):
    for x in range(0, lebar):
        temp = (temp << 1) | (bitmapB[y][x] & 0x1)
        hitungBit += 1

        if hitungBit == 8:
            if temp == 0:
                selesai = True
                break
            pesan += chr(temp)
            temp = 0
            hitungBit = 0
            if pesan.endswith("###"):
                pesan = pesan[:-3]
                selesai = True
                break
    if selesai:
        break

print("Pesan hasil dekripsi (Channel Blue):", pesan)
