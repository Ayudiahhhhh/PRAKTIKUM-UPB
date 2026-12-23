print("=== KALKULATOR PAJAK PPH 21 ===")

pkp = float(input("Masukkan Penghasilan Kena Pajak (PKP) tahunan: Rp "))

# Validasi dan perhitungan pajak progresif
if pkp < 0:
    print("PKP tidak boleh bernilai negatif!")

elif pkp <= 60000000:
    pajak = pkp * 0.05

elif pkp <= 250000000:
    pajak = (60000000 * 0.05) + \
            ((pkp - 60000000) * 0.15)

elif pkp <= 500000000:
    pajak = (60000000 * 0.05) + \
            (190000000 * 0.15) + \
            ((pkp - 250000000) * 0.25)

else:
    pajak = (60000000 * 0.05) + \
            (190000000 * 0.15) + \
            (250000000 * 0.25) + \
            ((pkp - 500000000) * 0.30)

if pkp >= 0:
    print("\n=== HASIL PERHITUNGAN PAJAK ===")
    print("PKP Tahunan : Rp", format(pkp, ",.0f"))
    print("Total Pajak : Rp", format(pajak, ",.0f"))
    print("PKP Setelah Pajak: Rp", format(pkp - pajak, ",.0f"))
