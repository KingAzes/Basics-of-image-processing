from collections import deque
from PIL import Image, ImageFilter

def binerkan_citra(path_gambar, threshold=128):
    img = Image.open(path_gambar).convert("L")
    return img.point(lambda p: 255 if p >= threshold else 0)

def deteksi_nilai_objek(img_biner):
    w, h = img_biner.size
    px = img_biner.load()
    tepi = (
        [px[(x, 0)] for x in range(w)] +
        [px[(x, h - 1)] for x in range(w)] +
        [px[(0, y)] for y in range(h)] +
        [px[(w - 1, y)] for y in range(h)]
    )
    latar = 255 if tepi.count(255) > tepi.count(0) else 0
    return 0 if latar == 255 else 255

def dilasi(img, jumlah_iterasi, nilai_objek=255):
    hasil = img.copy()
    flt = ImageFilter.MaxFilter(3) if nilai_objek == 255 else ImageFilter.MinFilter(3)
    for _ in range(jumlah_iterasi):
        hasil = hasil.filter(flt)
    return hasil

def erosi(img, jumlah_iterasi, nilai_objek=255):
    hasil = img.copy()
    flt = ImageFilter.MinFilter(3) if nilai_objek == 255 else ImageFilter.MaxFilter(3)
    for _ in range(jumlah_iterasi):
        hasil = hasil.filter(flt)
    return hasil

def analisis_komponen(img_biner, nilai_target):
    w, h = img_biner.size
    px = img_biner.load()
    visited = [[False] * h for _ in range(w)]
    daftar_komponen = []

    for x in range(w):
        for y in range(h):
            if px[(x, y)] == nilai_target and not visited[x][y]:
                q = deque([(x, y)])
                visited[x][y] = True
                luas = 0
                menyentuh_tepi = False
                while q:
                    cx, cy = q.popleft()
                    luas += 1
                    if cx == 0 or cy == 0 or cx == w - 1 or cy == h - 1:
                        menyentuh_tepi = True
                    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < w and 0 <= ny < h and not visited[nx][ny] and px[(nx, ny)] == nilai_target:
                            visited[nx][ny] = True
                            q.append((nx, ny))
                daftar_komponen.append((luas, menyentuh_tepi))

    daftar_komponen.sort(key=lambda item: item[0], reverse=True)
    return daftar_komponen

def closing_otomatis_virus(img_biner, maks_iterasi=30):
    nilai_objek = deteksi_nilai_objek(img_biner)
    nilai_latar = 0 if nilai_objek == 255 else 255
    hasil_terbaik = img_biner.copy()
    iterasi_optimal = 0

    for k in range(1, maks_iterasi + 1):
        kandidat = erosi(dilasi(img_biner, k, nilai_objek), k, nilai_objek)
        komp_objek = analisis_komponen(kandidat, nilai_objek)
        komp_latar = analisis_komponen(kandidat, nilai_latar)
        if not komp_objek:
            break

        lubang_internal = [luas for luas, tepi in komp_latar if not tepi]
        luas_terbesar = komp_objek[0][0]
        fragmen_kecil = [luas for luas, _ in komp_objek if 2 <= luas < 0.10 * luas_terbesar]

        hasil_terbaik = kandidat
        iterasi_optimal = k
        print(f"Iterasi {k}: Virus={len(komp_objek)}, Lubang={len(lubang_internal)}, Fragmen={len(fragmen_kecil)}")

        if len(lubang_internal) == 0 and len(fragmen_kecil) == 0:
            break

    return hasil_terbaik, iterasi_optimal

if __name__ == "__main__":
    img_biner = binerkan_citra("Virus.png")
    hasil, iterasi = closing_otomatis_virus(img_biner)
    hasil.save("hasil_closing_otomatis.png")
    hasil.show()
    print(f"Closing otomatis berhenti pada iterasi ke-{iterasi}.")
