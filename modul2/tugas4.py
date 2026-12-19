
print("=" * 48)
print("VERIFIKASI BEASISWA MAHASISWA".center(48))
print("=" * 48)

# Input Data Mahasiswa
nama = input("Nama Mahasiswa       : ")
ipk = float(input("IPK                  : "))
penghasilan = float(input("Penghasilan Orang Tua: Rp "))
semester = int(input("Semester             : "))

# Proses Verifikasi Boolean
syarat_ipk = ipk >= 3.50
syarat_penghasilan = penghasilan <= 4000000
syarat_semester = semester >= 3

lolos = syarat_ipk and syarat_penghasilan and syarat_semester

# Hasil Verifikasi
print("\n" + "-" * 48)
print("HASIL VERIFIKASI BEASISWA".center(48))
print("-" * 48)

print(f"Nama             : {nama}")
print(f"Memenuhi IPK     : {syarat_ipk}")
print(f"Memenuhi Penghasilan: {syarat_penghasilan}")
print(f"Memenuhi Semester: {syarat_semester}")
print("-" * 48)

if lolos:
    print("STATUS: LOLOS BEASISWA")
else:
    print("STATUS: TIDAK LOLOS BEASISWA")

print("=" * 48)
