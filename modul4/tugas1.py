print("=== KALKULATOR FAKTORIAL & KOMBINASI ===")

n = int(input("Masukkan nilai n: "))
r = int(input("Masukkan nilai r: "))

if n < 0 or r < 0 or r > n:
    print("Input tidak valid!")
else:
    # Menghitung faktorial n
    faktorial_n = 1
    i = 1

    while i <= n:
        faktorial_n *= i
        i += 1

    # Menghitung faktorial r
    faktorial_r = 1
    i = 1

    while i <= r:
        faktorial_r *= i
        i += 1

    # Menghitung faktorial (n-r)
    faktorial_selisih = 1
    i = 1

    while i <= (n - r):
        faktorial_selisih *= i
        i += 1

    # Menghitung kombinasi
    kombinasi = faktorial_n // (
        faktorial_r * faktorial_selisih
    )

    print("\n=== HASIL PERHITUNGAN ===")
    print("Faktorial", n, "! =", faktorial_n)
    print("Kombinasi", n, "C", r, "=", kombinasi)
