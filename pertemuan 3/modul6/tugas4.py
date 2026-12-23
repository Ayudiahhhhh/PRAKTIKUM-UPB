
# Fungsi Rekursif Tower of Hanoi
def hanoi(n: int, asal: str, bantuan: str, tujuan: str) -> int:
    if n == 1:
        print(f"Pindahkan piringan 1 : {asal} -> {tujuan}")
        return 1

    # Memindahkan n-1 piringan ke pasak bantuan
    langkah1 = hanoi(n - 1, asal, tujuan, bantuan)

    # Memindahkan piringan terbesar ke tujuan
    print(f"Pindahkan piringan {n} : {asal} -> {tujuan}")

    # Memindahkan n-1 piringan dari bantuan ke tujuan
    langkah2 = hanoi(n - 1, bantuan, asal, tujuan)

    return langkah1 + 1 + langkah2


# Data Input
jumlah = 3

print("=" * 48)
print("          TOWER OF HANOI REKURSIF UPB")
print("=" * 48)
print(f"Jumlah Piringan : {jumlah}")
print("Pasak Asal      : A")
print("Pasak Bantuan   : B")
print("Pasak Tujuan    : C")
print("-" * 48)

# Memanggil fungsi
total = hanoi(jumlah, "A", "B", "C")

print("-" * 48)
print(f"Total Langkah   : {total}")
print("=" * 48)
