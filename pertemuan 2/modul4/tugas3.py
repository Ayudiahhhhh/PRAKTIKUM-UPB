print("=== POLA SEGITIGA PASCAL ===")

n = int(input("Masukkan jumlah baris: "))

for i in range(n):
    # Mencetak spasi agar membentuk segitiga
    for spasi in range(n - i - 1):
        print(" ", end="")

    angka = 1

    # Menghitung dan mencetak angka Pascal
    for j in range(i + 1):
        print(angka, end=" ")

        angka = angka * (i - j) // (j + 1)

    print()
