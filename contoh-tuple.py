# --- CONTOH TUPLE ---
# Tuple menggunakan kurung biasa ()

# 1. Membuat Tuple
koordinat = (10.5, -7.2, 10.5)
print(f"\nTuple awal: {koordinat}")

# 2. Mengakses elemen (sama seperti List)
print(f"Elemen kedua: {koordinat[1]}")  # Output: -7.2

# 3. TIDAK BISA diubah (karena Tuple 'immutable')
# Baris di bawah ini akan menghasilkan error jika dijalankan:
# koordinat[0] = 5.0
# print("Tuple tidak bisa diubah!")

# 4. Mengecek jumlah elemen duplikat
print(f"Jumlah elemen 10.5: {koordinat.count(10.5)}")

# 5. Mencari indeks elemen
print(f"Indeks dari -7.2: {koordinat.index(-7.2)}")
