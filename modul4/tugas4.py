print("=== KONVERSI DESIMAL KE BINER ===")

desimal = int(input("Masukkan bilangan desimal: "))

if desimal < 0:
    print("Masukkan bilangan bulat nonnegatif!")
else:
    angka = desimal
    biner = ""

    if angka == 0:
        biner = "0"

    while angka > 0:
        sisa = angka % 2
        biner = str(sisa) + biner
        angka = angka // 2

    print("Bilangan Desimal :", desimal)
    print("Bilangan Biner   :", biner)
