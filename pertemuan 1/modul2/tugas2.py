
print("=" * 48)
print("PECAHAN KEMBALIAN ATM KAMPUS".center(48))
print("=" * 48)

# Input Nominal Penarikan
uang = int(input("Masukkan Nominal Penarikan: Rp "))

# Proses Pecahan Uang
seratus = uang // 100000
sisa = uang % 100000

lima_puluh = sisa // 50000
sisa = sisa % 50000

dua_puluh = sisa // 20000
sisa = sisa % 20000

# Hasil Pecahan
print("\n" + "-" * 48)
print("RINCIAN PECAHAN UANG".center(48))
print("-" * 48)

print(f"Rp 100.000 : {seratus} lembar")
print(f"Rp  50.000 : {lima_puluh} lembar")
print(f"Rp  20.000 : {dua_puluh} lembar")
print("-" * 48)
print(f"Sisa Uang  : Rp {sisa:,}")
print("=" * 48)
