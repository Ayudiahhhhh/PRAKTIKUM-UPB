print("=" * 48)
print("Invoice Pengadaan Buku Lab".upper().center(48))
print("=" * 48)
# input data barang
nama  = input("Nama Barang    : ")
harga  = float(input("Harga Satuan   : "))
jumlah  = int(input("Jumlah Unit    : "))

# Proses Perhitungan
subtotal = harga * jumlah
ppn = subtotal * 0.11
total = subtotal + ppn

# Cetak Nota Transaksi
print("\n" + "#" * 48)
print("NOTA TRANSAKSI PEMBELIAN".center(48))
print("#" * 48)
print(f"Nama Barang : {nama}")
print(f"Harga Satuan: Rp {harga:,.2f}")
print(f"Jumlah Unit : {jumlah}")
print("-" * 48)
print(f"Subtotal    : Rp {subtotal:>15,.2f}")
print(f"PPN 11%     : Rp {ppn:>15,.2f}")
print("=" * 48)
print(f"TOTAL       : Rp {total:>15,.2f}")
print("=" * 48)
print("Terima kasih telah melakukan pembelian.")