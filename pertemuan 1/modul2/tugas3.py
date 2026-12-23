
print("=" * 48)
print("KALKULATOR RUANG SERVER LAB".center(48))
print("=" * 48)

# Input Dimensi Ruangan
panjang = float(input("Panjang Ruangan : "))
lebar = float(input("Lebar Ruangan   : "))
tinggi = float(input("Tinggi Ruangan  : "))

# Proses Perhitungan
luas = panjang * lebar
volume = panjang * lebar * tinggi

# Hasil Perhitungan
print("\n" + "-" * 48)
print("HASIL PERHITUNGAN RUANG SERVER".center(48))
print("-" * 48)

print(f"Panjang Ruangan : {panjang:.2f} meter")
print(f"Lebar Ruangan   : {lebar:.2f} meter")
print(f"Tinggi Ruangan  : {tinggi:.2f} meter")
print("-" * 48)
print(f"Luas Lantai     : {luas:.2f} m2")
print(f"Volume Ruangan  : {volume:.2f} m3")
print("=" * 48)
