from PIL import Image

CITRA = Image.open('duapanah.png')
PIXEL = CITRA.load()
lebar = CITRA.size[0]
tinggi = CITRA.size[1]

bitmapGray = [[0 for _ in range(lebar)] for _ in range(tinggi)]
frekuensi = [0 for _ in range(256)]

for y in range(0, tinggi):
    for x in range(0, lebar):
        gray = round((PIXEL[x, y][0] + PIXEL[x, y][1] + PIXEL[x, y][2]) / 3)
        bitmapGray[y][x] = gray
        frekuensi[gray] = frekuensi[gray] + 1

# 1. Buat daftar simpul awal: [frekuensi, [[nilai_gray, kode_bit]]]
simpul = []
for nilai in range(256):
    if frekuensi[nilai] > 0:
        simpul.append([frekuensi[nilai], [[nilai, ""]]])

# 2. Bangun pohon Huffman manual (gabungkan 2 simpul berfrekuensi terkecil)
if len(simpul) == 1:
    simpul[0][1][0][1] = "0"
else:
    while len(simpul) > 1:
        # Cari indeks frekuensi terkecil pertama dan kedua
        idx1 = 0
        for i in range(1, len(simpul)):
            if simpul[i][0] < simpul[idx1][0]:
                idx1 = i
        s1 = simpul.pop(idx1)

        idx2 = 0
        for i in range(1, len(simpul)):
            if simpul[i][0] < simpul[idx2][0]:
                idx2 = i
        s2 = simpul.pop(idx2)

        # Cabang kiri diberi prefix '0', cabang kanan diberi prefix '1'
        for item in s1[1]:
            item[1] = "0" + item[1]
        for item in s2[1]:
            item[1] = "1" + item[1]

        simpul.append([s1[0] + s2[0], s1[1] + s2[1]])

kodeHuffman = {}
balikHuffman = {}
for item in simpul[0][1]:
    kodeHuffman[item[0]] = item[1]
    balikHuffman[item[1]] = item[0]

# 3. Enkode seluruh piksel menjadi deretan bit
daftarBit = []
for y in range(0, tinggi):
    for x in range(0, lebar):
        daftarBit.append(kodeHuffman[bitmapGray[y][x]])
bitstream = "".join(daftarBit)

bitAsli = lebar * tinggi * 8
bitKompresi = len(bitstream)
rasio = (bitKompresi / bitAsli) * 100

print("Ukuran Asli (bit)         :", bitAsli)
print("Ukuran Huffman (bit)      :", bitKompresi)
print("Rasio Kompresi            :", round(rasio, 2), "%")

# 4. Dekompresi kembali dari bitstream ke citra
CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

bufferBit = ""
posisi = 0
for bit in bitstream:
    bufferBit = bufferBit + bit
    if bufferBit in balikHuffman:
        val = balikHuffman[bufferBit]
        y = posisi // lebar
        x = posisi % lebar
        PIXELHASIL[x, y] = (val, val, val)
        posisi = posisi + 1
        bufferBit = ""

CITRAHASIL.save('hasilhuffman.png')
CITRAHASIL.show()