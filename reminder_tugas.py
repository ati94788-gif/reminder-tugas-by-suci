import os
from datetime import datetime

FILE = "tugas.txt"

# ------------------------
#  FUNGSI WARNA (BIAR RAPI)
# ------------------------
class Warna:
    HEADER = "\033[95m"
    OKBLUE = "\033[94m"
    OKGREEN = "\033[92m"
    WARNING = "\033[93m"
    FAIL = "\033[91m"
    ENDC = "\033[0m"
    BOLD = "\033[1m"

# ------------------------
#   LOAD DATA DARI FILE
# ------------------------
def load_tugas():
    tugas = []
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            for baris in f:
                nama, deadline = baris.strip().split("|")
                tugas.append({"nama": nama, "deadline": deadline})
    return tugas

# ------------------------
#   SAVE DATA KE FILE
# ------------------------
def save_tugas(tugas):
    with open(FILE, "w") as f:
        for t in tugas:
            f.write(f"{t['nama']}|{t['deadline']}\n")

# ------------------------
#   TAMBAH TUGAS
# ------------------------
def tambah_tugas(tugas):
    print(Warna.OKBLUE + "\n=== Tambah Tugas ===" + Warna.ENDC)
    nama = input("Nama tugas : ")
    deadline = input("Deadline (contoh: 25 Mei 2025) : ")

    tugas.append({"nama": nama, "deadline": deadline})
    save_tugas(tugas)

    print(Warna.OKGREEN + "\n✓ Tugas berhasil ditambahkan!\n" + Warna.ENDC)

# ------------------------
#   LIHAT TUGAS
# ------------------------
def lihat_tugas(tugas):
    print(Warna.HEADER + "\n=== DAFTAR TUGAS ===" + Warna.ENDC)

    if len(tugas) == 0:
        print(Warna.WARNING + "Belum ada tugas yang tersimpan.\n" + Warna.ENDC)
        return

    print(Warna.BOLD + "No | Nama Tugas                  | Deadline" + Warna.ENDC)
    print("-" * 50)
    
    for i, t in enumerate(tugas):
        print(f"{i+1:<3}| {t['nama']:<25} | {t['deadline']}")

    print()

# ------------------------
#   HAPUS TUGAS
# ------------------------
def hapus_tugas(tugas):
    lihat_tugas(tugas)
    if len(tugas) == 0:
        return

    try:
        pilih = int(input("Masukkan nomor tugas untuk dihapus : "))
        if 1 <= pilih <= len(tugas):
            del tugas[pilih-1]
            save_tugas(tugas)
            print(Warna.FAIL + "\n✓ Tugas berhasil dihapus!\n" + Warna.ENDC)
        else:
            print(Warna.FAIL + "\nNomor tidak valid.\n" + Warna.ENDC)
    except:
        print(Warna.FAIL + "\nInput harus angka.\n" + Warna.ENDC)

# ------------------------
#   MENU UTAMA
# ------------------------
def main():
    tugas = load_tugas()

    while True:
        print(Warna.BOLD + """
=================================
       PROGRAM REMINDER TUGAS
=================================
1. Tambah Tugas
2. Lihat Tugas
3. Hapus Tugas
4. Keluar
""" + Warna.ENDC)

        menu = input("Pilih menu (1-4): ")

        if menu == "1":
            tambah_tugas(tugas)
        elif menu == "2":
            lihat_tugas(tugas)
        elif menu == "3":
            hapus_tugas(tugas)
        elif menu == "4":
            print(Warna.OKGREEN + "\nSampai jumpa! Semangat belajar ya 💗\n" + Warna.ENDC)
            break
        else:
            print(Warna.FAIL + "\nPilihan tidak valid.\n" + Warna.ENDC)

main()
