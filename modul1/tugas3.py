print("=== TABEL MENU KANTIN UPB ===")
hkd, hnm, hsks = "KODE", "MENU", "HARGA"
print("=" * 48)
# {hkd:<7} => angka 7 merupakan width/lebar tabel,
# simbol < digunakan untuk rata kiri, 
# simbol > digunakan untuk rata kanan,
# simbol ^ digunakan untuk rata tengah
fmt = f"| {hkd:<7} | {hnm:<22} | {hsks:^10} |"
print(fmt)
print("-" * 48)
# {5000.50:>10.2f} =>2f menampilkan 2 angka desimal di belakang setelah titik. 
#dapat didefinisikan juga dengan 3f, 4f, dst.
#dapat kita masukan 5000.50/ 10000 maka otomatis akan menampilkan 2 angka dibelakang koma.
print(f"| {'MA26001':<7} | {'Dimsum Goreng':<22} | {5000.50:>10.2f} |")
print(f"| {'MB26002':<7} | {'Mie Goreng':<22} | {10000:>10.2f} |")
print(f"| {'ME26002':<7} | {'Mie Ayam':<22} | {15000:>10.2f} |")
print(f"| {'MC26003':<7} | {'Ayam Geprek':<22} | {13000:>10.2f} |")
print(f"| {'MD26004':<7} | {'Le Mineral':<22} | {5000:>10.2f} |")
print("=" * 48)