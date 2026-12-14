from PIL import Image

lebar = 200
tinggi = 200

CITRAHASIL = Image.new(mode="RGB", size=(lebar, tinggi))
PIXELHASIL = CITRAHASIL.load()

# Membuat objek kotak putih (255) di atas latar hitam (0)
for y in range(0, tinggi):
    for x in range(0, lebar):
        if 50 <= x < 150 and 50 <= y < 150:
            PIXELHASIL[x, y] = (255, 255, 255)
        else:
            PIXELHASIL[x, y] = (0, 0, 0)

CITRAHASIL.save('citra_biner_uji.png')
CITRAHASIL.show()
