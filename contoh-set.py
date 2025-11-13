# --- CONTOH SET ---
# Set menggunakan kurung kurawal {}

# 1. Membuat Set (Perhatikan: duplikat 'angka' akan otomatis hilang)
angka_unik = {1, 2, 3, 4, 3, 2, 5}
print(f"\nSet awal: {angka_unik}")  # Output: {1, 2, 3, 4, 5}

# 2. Menambah elemen (jika elemen sudah ada, tidak akan berubah)
angka_unik.add(6)
angka_unik.add(1)  # Mencoba menambah '1' lagi (tidak akan berefek)
print(f"Set setelah ditambah: {angka_unik}")

# 3. Menghapus elemen
angka_unik.remove(3)
print(f"Set setelah 'remove' 3: {angka_unik}")

# 4. Operasi Himpunan (Contoh: Gabungan/Union)
set_lain = {5, 6, 7, 8}
print(f"Gabungan (union): {angka_unik.union(set_lain)}")

# 5. Mengecek keanggotaan (sangat cepat)
print(f"Apakah 7 ada di set? {7 in angka_unik}")  # Output: False
