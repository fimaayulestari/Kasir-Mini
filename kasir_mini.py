barang = {}

def tambah():
    kode = input("Kode barang : ")
    nama = input("Nama barang : ")

    while True:
        harga = input("Harga : ")
        if harga.isdigit():
            harga = int(harga)
            break
        else:
            print("Harus angka!")

    while True:
        stok = input("Stok : ")
        if stok.isdigit():
            stok = int(stok)
            break
        else:
            print("Harus angka!")

    barang[kode] = {"nama": nama, "harga": harga, "stok": stok}
    print("Barang berhasil ditambahkan!")

def tampil():
    print("\n--- DAFTAR BARANG ---")
    if not barang:
        print("Belum ada barang")
    else:
        for kode, data in barang.items():
            print(kode, data["nama"], "- Rp", data["harga"], "- Stok:", data["stok"])

def ubah():
    kode = input("Kode barang : ")
    if kode not in barang:
        print("Barang belum dimasukkan")
        return

    nama = input("Nama baru : ")

    while True:
        harga = input("Harga baru : ")
        if harga.isdigit():
            harga = int(harga)
            break
        else:
            print("Harus angka!")

    while True:
        stok = input("Stok baru : ")
        if stok.isdigit():
            stok = int(stok)
            break
        else:
            print("Harus angka!")

    barang[kode]["nama"] = nama
    barang[kode]["harga"] = harga
    barang[kode]["stok"] = stok

    print("Barang berhasil diubah!")

def hapus():
    kode = input("Kode barang : ")
    if kode in barang:
        del barang[kode]
        print("Barang berhasil dihapus!")
    else:
        print("Barang belum dimasukkan")

def transaksi():
    total = 0
    print("\n--- TRANSAKSI ---")

    while True:
        kode = input("Kode barang (0 selesai) : ")

        if kode == "0":
            break

        if kode not in barang:
            print("Barang belum dimasukkan")
            continue

        while True:
            jumlah = input("Jumlah : ")
            if jumlah.isdigit():
                jumlah = int(jumlah)
                break
            else:
                print("Harus angka!")

        if jumlah <= barang[kode]["stok"]:
            subtotal = barang[kode]["harga"] * jumlah
            barang[kode]["stok"] -= jumlah
            total += subtotal
            print("Subtotal : Rp", subtotal)
        else:
            print("Stok tidak cukup!")

    print("\nTOTAL BAYAR : Rp", total)

while True:
    print("\n===== MENU KASIR =====")
    print("1. Tambah Barang")
    print("2. Lihat Barang")
    print("3. Ubah Barang")
    print("4. Hapus Barang")
    print("5. Transaksi")
    print("0. Keluar")

    pilih = input("Pilih : ")

    if pilih == "1":
        tambah()
    elif pilih == "2":
        tampil()
    elif pilih == "3":
        ubah()
    elif pilih == "4":
        hapus()
    elif pilih == "5":
        transaksi()
    elif pilih == "0":
        print("Program selesai")
        break
    else:
        print("Pilihan salah!")
