
# Data awal antrian mahasiswa
antrian = [
    "Ahmad",
    "Budi",
    "Citra",
    "Dimas"
]

print("=== SISTEM ANTRIAN PENGAMBILAN IJAZAH ===")
print(f"Antrian Awal ({len(antrian)} mahasiswa): {antrian}")

# Mahasiswa baru masuk antrian
antrian.append("Eka")

print("\nMahasiswa Baru Masuk : Eka")
print(f"Antrian Sekarang     : {antrian}")

# Melayani mahasiswa pertama (FIFO)
dilayani = antrian.pop(0)

print("\n" + "=" * 70)
print("\t\tLAYANAN PENGAMBILAN IJAZAH")
print("=" * 70)
print(f"Mahasiswa Dilayani : {dilayani}")
print(f"Sisa Antrian       : {antrian}")

# Menambahkan mahasiswa baru berikutnya
antrian.append("Farhan")

print("\nMahasiswa Baru Masuk : Farhan")
print(f"Antrian Terbaru      : {antrian}")

# Melayani mahasiswa berikutnya
dilayani = antrian.pop(0)

print("\nMahasiswa Dilayani : " + dilayani)
print(f"Sisa Antrian      : {antrian}")
print("=" * 70)
