
print("=" * 48)
print("KALKULATOR ANGSURAN LAPTOP".center(48))
print("=" * 48)

# Input Data Pembiayaan
nama = input("Nama Mahasiswa       : ")
harga = float(input("Harga Laptop         : Rp "))
bunga = float(input("Bunga Per Bulan (%)  : "))
tenor = int(input("Lama Cicilan (Bulan) : "))

# Proses Perhitungan
rate = bunga / 100

if rate == 0:
    cicilan = harga / tenor
else:
    cicilan = harga * rate / (1 - (1 + rate) ** (-tenor))

total_bayar = cicilan * tenor
total_bunga = total_bayar - harga

# Hasil Simulasi
print("\n" + "-" * 48)
print("RINCIAN ANGSURAN LAPTOP".center(48))
print("-" * 48)

print(f"Nama Mahasiswa : {nama}")
print(f"Harga Laptop   : Rp {harga:,.2f}")
print(f"Bunga Per Bulan: {bunga:.2f}%")
print(f"Lama Cicilan   : {tenor} Bulan")
print("-" * 48)

print(f"Cicilan/Bulan  : Rp {cicilan:,.2f}")
print(f"Total Bunga    : Rp {total_bunga:,.2f}")
print(f"Total Pembayaran: Rp {total_bayar:,.2f}")

print("=" * 48)
print("Terima kasih telah menggunakan layanan kami!")
