
# Fungsi Sortir Katalog Produk
def sortir_produk(data: list[dict], kriteria: str) -> list[dict]:
    if kriteria not in ("harga", "stok"):
        return []

    return sorted(data, key=lambda p: p[kriteria])


# Data Katalog Produk
produk = [
    {"nama": "Keyboard", "harga": 150000, "stok": 20},
    {"nama": "Mouse", "harga": 75000, "stok": 35},
    {"nama": "Monitor", "harga": 1500000, "stok": 10},
    {"nama": "Headset", "harga": 250000, "stok": 15},
    {"nama": "Flashdisk", "harga": 50000, "stok": 40}
]

# Pengurutan berdasarkan harga dan stok
urut_harga = sortir_produk(produk, "harga")
urut_stok = sortir_produk(produk, "stok")

print("=" * 58)
print("          KATALOG INVENTARIS PERANGKAT UPB")
print("=" * 58)

print("\n--- URUTAN BERDASARKAN HARGA ---")
for p in urut_harga:
    print(f"{p['nama']:<12} | Rp {p['harga']:>10,} | Stok: {p['stok']}")

print("\n--- URUTAN BERDASARKAN STOK ---")
for p in urut_stok:
    print(f"{p['nama']:<12} | Rp {p['harga']:>10,} | Stok: {p['stok']}")

print("=" * 58)
