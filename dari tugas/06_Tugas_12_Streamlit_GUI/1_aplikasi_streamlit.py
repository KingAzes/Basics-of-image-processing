import streamlit as st
from PIL import Image, ImageFilter

def binerisasi():
    global batas, col1, tinggi, lebar
    for y in range(0, tinggi):
        for x in range(0, lebar):
            R = matrik[x, y][0]
            G = matrik[x, y][1]
            B = matrik[x, y][2]
            gray = int((R + G + B) / 3)
            if gray > batas:
                pikselbiner[x, y] = (255, 255, 255)
            else:
                pikselbiner[x, y] = (0, 0, 0)
    col1.image(biner, "Biner PCD", width=200)

def monokrom():
    global pilih, cola, tinggi, lebar
    for y in range(0, tinggi):
        for x in range(0, lebar):
            R = matrik[x, y][0]
            G = matrik[x, y][1]
            B = matrik[x, y][2]
            gray = int((R + G + B) / 3)
            match pilih:
                case "Red": pikselhasil[x, y] = (gray, 0, 0)
                case "Green": pikselhasil[x, y] = (0, gray, 0)
                case "Blue": pikselhasil[x, y] = (0, 0, gray)
                case "Cyan": pikselhasil[x, y] = (0, gray, gray)
                case "Magenta": pikselhasil[x, y] = (gray, 0, gray)
                case "Yellow": pikselhasil[x, y] = (gray, gray, 0)
                case "Gray": pikselhasil[x, y] = (gray, gray, gray)
    cola.image(hasil, width=200)

image = Image.open('flower.png').convert("RGB")
grayscale = image.convert("L")
tepi = grayscale.filter(ImageFilter.FIND_EDGES)
sketsa = tepi.point(lambda x: 0 if x > 25 else 255)

lebar = image.size[0]
tinggi = image.size[1]
hasil = Image.new(mode="RGB", size=(lebar, tinggi))
biner = Image.new(mode="RGB", size=(lebar, tinggi))
matrik = image.load()
pikselbiner = biner.load()
pikselhasil = hasil.load()

tab1, tab2, tab3 = st.tabs(["Warna", "Monochrom", "B/W"])
kol1, kol2, kol3 = tab1.columns(3)
cola, colb = tab2.columns(2)
col1, col2 = tab3.columns(2)

batas = col2.slider('Pick a number', 0, 255, 128, on_change=binerisasi)
pilih = colb.radio("Jenis", ["Red", "Green", "Blue", "Cyan", "Magenta", "Yellow", "Gray"], index=None)
colb.write(pilih)

if col2.button("Thresshold"):
    binerisasi()
if colb.button("Proses"):
    monokrom()

for y in range(0, tinggi):
    for x in range(0, lebar):
        R = matrik[x, y][0]
        G = matrik[x, y][1]
        B = matrik[x, y][2]
        gray = int((R + G + B) / 3)
        pikselhasil[x, y] = (0, G, B)
        if gray > 128:
            pikselbiner[x, y] = (255, 255, 255)
        else:
            pikselbiner[x, y] = (0, 0, 0)

kol1.image(image, caption='Bunga indah nan cantik', width=200)
kol2.image(tepi, caption='Deteksi Tepi')
kol3.image(sketsa, caption='Sketsa Bunga')
