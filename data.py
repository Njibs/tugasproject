# ============================================================
# FILE: data.py
# Isi: data tetap (konstanta) seperti harga BBM dan info SPBU.
# Kalau mau ganti harga atau nama SPBU, cukup ubah di file ini.
# ============================================================

import os

# Harga per liter (hanya CONTOH, silakan sesuaikan)
HARGA_BBM = {
    "Pertalite": 10000,
    "Pertamax": 12500,
    "Pertamax Turbo": 14000,
    "Dexlite": 13000,
    "Pertamina Dex": 14500,
}

# Metode pembayaran yang tersedia
METODE_BAYAR = ["Tunai", "QRIS", "Debit"]

# Info SPBU yang tampil di kepala struk
NAMA_SPBU = "SPBU MERDEKA 34.12345"
ALAMAT_SPBU = "Jl. Contoh Raya No. 1, Jakarta"

# Jumlah karakter per baris pada struk
LEBAR_STRUK = 34

# Lokasi file tempat riwayat disimpan (satu folder dengan file ini)
FILE_RIWAYAT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "riwayat.csv")

