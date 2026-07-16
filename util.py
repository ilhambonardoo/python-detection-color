import numpy as np
import cv2

def get_limits(color):
    c = np.uint8([[color]])
    hsvC = cv2.cvtColor(c, cv2.COLOR_BGR2HSV)

    lowerLimit = hsvC[0][0][0] - 10, 100, 100
    upperLimit = hsvC[0][0][0] + 10, 255, 255

    lowerLimit = np.array(lowerLimit, dtype=np.uint8)
    upperLimit = np.array(upperLimit, dtype=np.uint8)

    return lowerLimit, upperLimit

# ==============================================================================
# CATATAN PENJELASAN KODE
# ==============================================================================
#
# 1. PUSTAKA YANG DIGUNAKAN (IMPORT):
#    - `numpy` digunakan untuk mengolah data berupa matriks/array angka.
#    - `cv2` (OpenCV) digunakan untuk fungsi pengolahan gambar dan konversi warna.
#
# 2. PROSES KONVERSI WARNA (c & hsvC):
#    - Warna BGR yang dimasukkan diubah dulu menjadi format array NumPy dengan
#      tipe data `uint8` agar bisa diproses oleh OpenCV.
#    - Fungsi `cv2.cvtColor` mengubah warna tersebut ke format HSV (Hue, Saturation,
#      Value) karena format ini jauh lebih stabil untuk mendeteksi warna di kondisi
#      pencahayaan yang berubah-ubah (terang/redup).
#
# 3. PENENTUAN BATAS RENTANG WARNA (lowerLimit & upperLimit):
#    - Kode mengambil nilai warna asli (Hue) dari koordinat `hsvC[0][0][0]`.
#    - BATAS BAWAH: Nilai Hue dikurangi 10 (rentang warna lebih muda), dengan
#      Saturation (kejenuhan) dan Value (kecerahan) dikunci di angka 100 agar
#      warna yang terlalu gelap/redup diabaikan.
#    - BATAS ATAS: Nilai Hue ditambah 10 (rentang warna lebih tua), dengan
#      Saturation dan Value diset maksimal ke 255 agar warna sekilas terang tetap
#      ikut terdeteksi.
#
# 4. HASIL AKHIR (RETURN):
#    - Kedua batas tersebut dibungkus kembali menjadi array NumPy (`uint8`) agar
#      siap dipakai langsung ke fungsi masking OpenCV (seperti `cv2.inRange`)
#      untuk memfilter warna pada kamera.
#
# 5. EFEK ANGKA MINUS (PENTING):
#    - Karena tipe data yang digunakan adalah `uint8` (hanya menerima angka positif
#      0–255), jika warna input memiliki nilai Hue rendah (seperti warna merah yang
#      mendekati 0), hasil pengurangan `- 10` akan menghasilkan angka minus.
#    - Angka minus ini akan otomatis berputar ke belakang menjadi angka besar
#      (misal -10 menjadi 246). Di OpenCV, batas maksimal nilai Hue adalah 180,
#      sehingga angka hasil putaran ini bisa membuat deteksi warna merah menjadi
#      kurang akurat.
#
# ==============================================================================