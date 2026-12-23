print("=== PENGGAJIAN ASISTEN LAB ===")

nama = input("Nama Asisten Lab: ")

try:
    jam_kerja = float(input("Total jam kerja mingguan: "))
    tarif = float(input("Tarif per jam normal (Rp): "))

    # Validasi input
    if jam_kerja < 0 or tarif < 0:
        print("Jam kerja dan tarif tidak boleh negatif!")

    else:
        # Menghitung gaji menggunakan if-else
        if jam_kerja <= 40:
            gaji = jam_kerja * tarif
            jam_lembur = 0

        else:
            jam_lembur = jam_kerja - 40
            gaji_normal = 40 * tarif
            upah_lembur = jam_lembur * (tarif * 1.5)

            gaji = gaji_normal + upah_lembur

        print("\n=== RINCIAN GAJI MINGGUAN ===")
        print("Nama Asisten :", nama)
        print("Jam Kerja    :", jam_kerja, "jam")
        print("Jam Lembur   :", jam_lembur, "jam")
        print("Total Gaji   : Rp", format(gaji, ",.0f"))

except ValueError:
    print("ERROR: Masukkan angka yang valid!")
