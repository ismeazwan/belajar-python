# --- CONTOH DICTIONARY ---
# Dictionary menggunakan kurung kurawal {kunci: nilai}

# 1. Membuat Dictionary
data_mahasiswa = {
    "nama": "Budi Hartono",
    "npm": "12345678",
    "jurusan": "Informatika",
    "aktif": True,
}
print(f"\nDictionary awal: {data_mahasiswa}")

# 2. Mengakses nilai (berdasarkan 'kunci', bukan indeks)
print(f"Nama mahasiswa: {data_mahasiswa['nama']}")
print(f"Jurusan: {data_mahasiswa.get('jurusan')}")

# 3. Mengubah nilai
data_mahasiswa["jurusan"] = "Sistem Informasi"
print(f"Dictionary setelah diubah: {data_mahasiswa}")

# 4. Menambah pasangan kunci-nilai baru
data_mahasiswa["semester"] = 3
print(f"Dictionary setelah ditambah: {data_mahasiswa}")

# 5. Menghapus pasangan kunci-nilai
del data_mahasiswa["npm"]
print(f"Dictionary setelah 'npm' dihapus: {data_mahasiswa}")

# 6. Melihat semua kunci (keys)
print(f"Semua kunci: {data_mahasiswa.keys()}")
