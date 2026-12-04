
# PROGRAM PERPUSTAKAAN MINI

buku = [
    "Belajar Python Untuk Pemula",
    "Bumi",
    "Laut Dalam",
    "Dilan 1990",
    "Bulan",
    "Terlupakan",
    "Sang Pemimpi",
    "Malem Di Rumah Angker",
    "Hujan Bersamamu",
    "Sahabat Selamanya"
]

buku_dipinjam = []

daftar_peminjam = []

def lihat_buku():
    print("\n=== DAFTAR BUKU ===")
    for i, judul in enumerate(buku, start=1):
        print(i, ".", judul)

def pinjam_buku():
    nama = input("Masukkan nama peminjam: ")
    lihat_buku()

    judul = input("Masukkan judul buku: ")

    if judul in buku:
        buku.remove(judul)
        buku_dipinjam.append(judul)
        daftar_peminjam.append(nama)

        print("Buku berhasil dipinjam!")
    else:
        print("Buku tidak tersedia!")

def kembalikan_buku():
    judul = input("Masukkan judul buku: ")

    if judul in buku_dipinjam:
        buku_dipinjam.remove(judul)
        buku.append(judul)

        print("Buku berhasil dikembalikan!")
    else:
        print("Buku tidak ditemukan!")

def lihat_pinjam():
    print("\n=== BUKU DIPINJAM ===")

    if len(buku_dipinjam) == 0:
        print("Belum ada buku yang dipinjam.")
    else:
        for judul in buku_dipinjam:
            print("-", judul)

def menu_peminjam():
    while True:
        print("\n=== MENU PEMINJAM ===")
        print("1. Lihat Buku")
        print("2. Pinjam Buku")
        print("3. Kembalikan Buku")
        print("4. Lihat Buku Dipinjam")
        print("5. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_buku()
        elif pilih == "2":
            pinjam_buku()
        elif pilih == "3":
            kembalikan_buku()
        elif pilih == "4":
            lihat_pinjam()
        elif pilih == "5":
            break
        else:
            print("Pilihan tidak valid!")

def menu_petugas():
    while True:
        print("\n=== MENU PETUGAS ===")
        print("1. Lihat Buku")
        print("2. Tambah Buku")
        print("3. Lihat Daftar Peminjam")
        print("4. Lihat Buku Dipinjam")
        print("5. Kembali")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            lihat_buku()

        elif pilih == "2":
            judul = input("Masukkan judul buku baru: ")

            if judul not in buku:
                buku.append(judul)
                print("Buku berhasil ditambahkan!")
            else:
                print("Buku sudah tersedia!")

        elif pilih == "3":
            print("\n=== DAFTAR PEMINJAM ===")

            if len(daftar_peminjam) == 0:
                print("Belum ada peminjam.")
            else:
                for nama in daftar_peminjam:
                    print("-", nama)

        elif pilih == "4":
            lihat_pinjam()

        elif pilih == "5":
            break

        else:
            print("Pilihan tidak valid!")

def main():
    while True:
        print("\n==========================")
        print("     PERPUSTAKAAN MINI")
        print("==========================")
        print("1. Peminjam")
        print("2. Petugas")
        print("3. Keluar")

        pilih = input("Pilih aktor: ")

        if pilih == "1":
            menu_peminjam()

        elif pilih == "2":
            menu_petugas()

        elif pilih == "3":
            print("Terima kasih telah menggunakan perpustakaan!")
            break

        else:
            print("Pilihan tidak valid!")

main()
