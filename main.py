import cv2
from PIL import Image
from util import get_limits

cap = cv2.VideoCapture(0)
yellow = [0, 255, 255]
while True:
    ret, frame = cap.read()
    hsvImage = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
    lowerLimit, upperLimit = get_limits(color=yellow)

    mask = cv2.inRange(hsvImage, lowerLimit, upperLimit)
    mask_ = Image.fromarray(mask)

    bbox = mask_.getbbox()

    if bbox is not None:
        x1, y1, x2, y2 = bbox
        frame = cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 5)

    cv2.imshow('frame', frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# ==============================================================================
# CATATAN PENJELASAN KODE UTAMA (PELACAK WARNA KUNING)
# ==============================================================================
#
# 1. PERSIAPAN AWAL:
#    - `cap = cv2.VideoCapture(0)` digunakan untuk menyalakan kamera bawaan laptop/PC.
#    - `yellow = [0, 255, 255]` adalah warna target yang ingin dicari, ditulis dalam
#      format BGR (Blue=0, Green=255, Red=255 yang kalau digabung jadi Kuning).
#
# 2. PROSES PEMBACAAN KAMERA (Looping `while True`):
#    - Kamera membaca gambar secara terus-menerus frame demi frame (`cap.read()`).
#    - Gambar dari kamera diubah ke format HSV agar deteksi warna lebih stabil.
#    - Fungsi `get_limits` (dari file `util.py` yang kita bahas sebelumnya) dipanggil
#      untuk mendapatkan ambang batas warna kuning (paling muda sampai paling tua).
#
# 3. PENYARINGAN WARNA (Masking):
#    - `cv2.inRange` bertugas menyaring gambar. Bagian yang berwarna kuning akan
#      diubah menjadi warna PUTIH, sedangkan warna selain kuning akan menjadi HITAM.
#
# 4. MEMBUAT KOTAK PEMBATAS (Bounding Box):
#    - Gambar hitam-putih tadi diubah ke format Pillow (`Image.fromarray`).
#    - Fungsi `mask_.getbbox()` secara cerdas mendeteksi koordinat terkecil dan
#      terbesar dari area berwarna PUTIH (lokasi benda kuning berada).
#
# 5. MENGGAMBAR KOTAK DI LAYAR:
#    - Jika benda kuning ditemukan (`if bbox is not None`), kode mengambil koordinatnya
#      (x1, y1 sebagai pojok kiri atas, dan x2, y2 sebagai pojok kanan bawah).
#    - `cv2.rectangle` menggambar kotak berwarna HIJAU `(0, 255, 0)` dengan tebal
#      garis 5 piksel di sekeliling benda kuning tersebut.
#
# 6. MENAMPILKAN & MENUTUP KAMERA:
#    - `cv2.imshow` menampilkan hasil video langsung di layar monitor.
#    - Jika kamu menekan tombol 'q' pada keyboard, program akan berhenti, kamera
#      dimatikan (`cap.release`), dan semua jendela program ditutup.
#
# ==============================================================================