
def statistik(*angka: float) -> tuple:
    if not angka:
        return 0, 0, 0

    # Mean (rata-rata)
    mean = sum(angka) / len(angka)

    # Mengurutkan data
    urut = sorted(angka)

    # Median (nilai tengah)
    n = len(urut)
    if n % 2 == 1:
        median = urut[n // 2]
    else:
        median = (urut[n // 2 - 1] + urut[n // 2]) / 2

    # Jangkauan (Range)
    rentang = max(angka) - min(angka)

    return mean, median, rentang


# Data Nilai Mahasiswa
nilai = (80, 75, 90, 85, 95, 70, 88)

# Memanggil Fungsi
rata, tengah, jangkauan = statistik(*nilai)

print("=" * 48)
print("       ANALISIS STATISTIK NILAI UPB       ")
print("=" * 48)
print(f"Data Nilai  : {nilai}")
print(f"Jumlah Data : {len(nilai)}")
print("-" * 48)
print(f"Mean        : {rata:.2f}")
print(f"Median      : {tengah:.2f}")
print(f"Jangkauan   : {jangkauan:.2f}")
print("=" * 48)
