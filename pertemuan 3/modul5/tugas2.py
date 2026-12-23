
# Matriks nilai 2 dimensi
matriks = [
    [10, 15, 20],
    [25, 30, 35],
    [40, 45, 50]
]

print("\n=== MATRIX FLATTENING ===")
print("Matriks Awal:")
for baris in matriks:
    print(baris)

# Meratakan matriks dan menyaring angka genap
angka_genap = [
    angka
    for baris in matriks
    for angka in baris
    if angka % 2 == 0
]

# Meratakan seluruh elemen matriks
list_1d = [
    angka
    for baris in matriks
    for angka in baris
]

print("=" * 52)
print(f"List 1D       : {list_1d}")
print(f"Angka Genap   : {angka_genap}")
print(f"Jumlah Genap  : {len(angka_genap)}")
print("=" * 52)
