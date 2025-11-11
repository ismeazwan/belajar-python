# Loop utama untuk terus menampilkan menu
while True:
    # 1. Menampilkan teks menu
    print("\n=== MENU SEDERHANA ===")
    print("1. Tampilkan 10 bilangan pertama")
    print("2. Tampilkan bilangan genap 1-20")
    print("3. Hitung jumlah 1-100")
    print("4. Keluar")

    # 2. Meminta input pilihan dari pengguna
    pilihan = input("Pilih menu: ")
    print("-" * 25)  # Garis pemisah

    # 3. Memproses pilihan pengguna
    if pilihan == "1":
        print("-> 10 BILANGAN PERTAMA:")
        for i in range(1, 11):
            print(i, end=" ")  # 'end' untuk mencetak ke samping
        print()  # Pindah baris baru

    elif pilihan == "2":
        print("-> BILANGAN GENAP 1-20:")
        for i in range(2, 21, 2):
            print(i, end=" ")
        print()

    elif pilihan == "3":
        print("-> HITUNG JUMLAH 1-100:")
        # Menggunakan sum() dan range() untuk cara cepat
        total = sum(range(1, 101))
        print(f"Hasil penjumlahan 1-100 adalah: {total}")

    elif pilihan == "4":
        print("Terima kasih! Keluar dari program. 👋")
        break  # Menghentikan loop 'while True'

    else:
        # Jika input bukan 1, 2, 3, atau 4
        print("Pilihan tidak valid. Silakan masukkan angka 1-4.")

    print("-" * 25)  # Garis pemisah
