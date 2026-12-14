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

def erosi(img, jumlah_iterasi, nilai_objek=255):
    hasil = img.copy()
    flt = ImageFilter.MinFilter(3) if nilai_objek == 255 else ImageFilter.MaxFilter(3)
    for _ in range(jumlah_iterasi):
        hasil = hasil.filter(flt)
    return hasil

def dilasi(img, jumlah_iterasi, nilai_objek=255):
    hasil = img.copy()
    flt = ImageFilter.MaxFilter(3) if nilai_objek == 255 else ImageFilter.MinFilter(3)
    for _ in range(jumlah_iterasi):
        hasil = hasil.filter(flt)
    return hasil

def hitung_objek_valid(img_biner, nilai_objek, luas_minimal=25):
    w, h = img_biner.size
    px = img_biner.load()
    visited = [[False] * h for _ in range(w)]
    daftar_luas = []

    for x in range(w):
        for y in range(h):
            if px[(x, y)] == nilai_objek and not visited[x][y]:
                q = deque([(x, y)])
                visited[x][y] = True
                luas = 0
                while q:
                    cx, cy = q.popleft()
                    luas += 1
                    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
                        nx, ny = cx + dx, cy + dy
                        if 0 <= nx < w and 0 <= ny < h and not visited[nx][ny] and px[(nx, ny)] == nilai_objek:
                            visited[nx][ny] = True
                            q.append((nx, ny))
                if luas >= luas_minimal:
                    daftar_luas.append(luas)

    return sorted(daftar_luas, reverse=True)

def opening_otomatis_koin(img_biner, maks_iterasi=35):
    nilai_objek = deteksi_nilai_objek(img_biner)
    koin_awal = hitung_objek_valid(img_biner, nilai_objek)
    jumlah_awal = len(koin_awal)
    iterasi_terbaik = 1
    jumlah_maksimal = jumlah_awal

    for k in range(1, maks_iterasi + 1):
        citra_tererosi = erosi(img_biner, k, nilai_objek)
        koin_sekarang = hitung_objek_valid(citra_tererosi, nilai_objek)
        jumlah_sekarang = len(koin_sekarang)
        print(f"Iterasi Erosi {k}: Terdeteksi {jumlah_sekarang} koin terpisah")

        if jumlah_sekarang == 0:
            break
        if jumlah_sekarang > jumlah_maksimal:
            jumlah_maksimal = jumlah_sekarang
            iterasi_terbaik = k
        elif jumlah_sekarang == jumlah_maksimal and jumlah_maksimal > jumlah_awal:
            break

    hasil_akhir = dilasi(erosi(img_biner, iterasi_terbaik, nilai_objek), iterasi_terbaik, nilai_objek)
    return hasil_akhir, iterasi_terbaik, jumlah_maksimal

if __name__ == "__main__":
    img_biner = binerkan_citra("Coin.png")
    hasil, iterasi, total_koin = opening_otomatis_koin(img_biner)
    hasil.save("hasil_opening_otomatis.png")
    hasil.show()
    print(f"Opening otomatis selesai pada iterasi ke-{iterasi}. Total koin terpisah: {total_koin} buah.")
