print("=== SISTEM PARKIR KAMPUS UPB ===")
print("1. Kendaraan Roda 2")
print("2. Kendaraan Roda 4")

jenis = int(input("Pilih jenis kendaraan: "))
jam = int(input("Masukkan lama parkir (jam): "))

if jam <= 0:
    print("Durasi parkir tidak valid!")

elif jenis == 1:
    tarif_dasar = 2000
    tarif_lanjut = 1000
    denda = 10000

    if jam <= 2:
        biaya = tarif_dasar
    else:
        biaya = tarif_dasar + (jam - 2) * tarif_lanjut

    if jam > 10:
        biaya += denda

    print("\nJenis Kendaraan: Roda 2")
    print("Lama Parkir:", jam, "jam")
    print("Total Biaya: Rp", biaya)

elif jenis == 2:
    tarif_dasar = 5000
    tarif_lanjut = 2000
    denda = 20000

    if jam <= 2:
        biaya = tarif_dasar
    else:
        biaya = tarif_dasar + (jam - 2) * tarif_lanjut

    if jam > 10:
        biaya += denda

    print("\nJenis Kendaraan: Roda 4")
    print("Lama Parkir:", jam, "jam")
    print("Total Biaya: Rp", biaya)

else:
    print("Pilihan kendaraan tidak tersedia!")

