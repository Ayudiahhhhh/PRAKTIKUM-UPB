print("=== SISTEM REKAPITULASI PRESENSI ===")

nama = input("Masukkan nama mahasiswa: ")
nim = input("Masukkan NIM: ")

presensi = []

print("\nMasukkan status kehadiran:")
print("H = Hadir | I = Izin | S = Sakit | A = Alpa")

for pertemuan in range(1, 15):
    while True:
        status = input(
            f"Pertemuan {pertemuan}: "
        ).upper()

        if status in ["H", "I", "S", "A"]:
            presensi.append(status)
            break
        else:
            print("Status tidak valid! Masukkan H/I/S/A.")

# Menghitung jumlah masing-masing status
hadir = 0
izin = 0
sakit = 0
alpa = 0

print("\n=== DETAIL PRESENSI ===")

for nomor, status in enumerate(presensi, start=1):
    print(f"Pertemuan {nomor}: {status}")

    if status == "H":
        hadir += 1
    elif status == "I":
        izin += 1
    elif status == "S":
        sakit += 1
    elif status == "A":
        alpa += 1

# Menghitung persentase kehadiran
persentase = (hadir / 14) * 100

print("\n=== REKAPITULASI PRESENSI ===")
print("Nama Mahasiswa :", nama)
print("NIM            :", nim)
print("Total Pertemuan:", 14)
print("Jumlah Hadir   :", hadir)
print("Jumlah Izin    :", izin)
print("Jumlah Sakit   :", sakit)
print("Jumlah Alpa    :", alpa)
print(f"Persentase     : {persentase:.2f}%")

# Menentukan status akhir
if persentase >= 75:
    print("Status Akhir   : MEMENUHI SYARAT")
else:
    print("Status Akhir   : TIDAK MEMENUHI SYARAT")
