# --- CONTOH LIST ---
# List menggunakan kurung siku []

# 1. Membuat List
buah = ["apel", "mangga", "jeruk", "apel"]
print(f"List awal: {buah}")

# 2. Mengakses elemen (berdasarkan indeks, dimulai dari 0)
print(f"Elemen pertama: {buah[0]}")  # Output: apel
print(f"Elemen terakhir: {buah[-1]}")  # Output: apel

# 3. Mengubah elemen (karena List 'mutable')
buah[1] = "anggur"
print(f"List setelah diubah: {buah}")

# 4. Menambah elemen baru
buah.append("durian")
print(f"List setelah ditambah 'append': {buah}")

# 5. Menghapus elemen
buah.remove("jeruk")
print(f"List setelah 'remove' jeruk: {buah}")

# 6. Mengecek jumlah elemen
print(f"Jumlah elemen: {len(buah)}")
