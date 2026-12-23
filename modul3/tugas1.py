print("=== KALKULATOR BMI ===")

try:
    berat = float(input("Masukkan berat badan (kg): "))
    tinggi = float(input("Masukkan tinggi badan (m): "))

    # Validasi input
    if berat <= 0 or tinggi <= 0:
        print("Berat dan tinggi badan harus lebih dari 0!")

    else:
        # Menghitung BMI
        bmi = berat / (tinggi ** 2)

        print("\n=== HASIL PERHITUNGAN BMI ===")
        print("Berat Badan :", berat, "kg")
        print("Tinggi Badan:", tinggi, "m")
        print("Nilai BMI   :", round(bmi, 2))

        # Klasifikasi BMI
        if bmi < 18.5:
            status = "Kurang"
        elif bmi < 25:
            status = "Normal"
        elif bmi < 30:
            status = "Kelebihan Berat"
        elif bmi < 35:
            status = "Obesitas I"
        else:
            status = "Obesitas Ekstrem"

        print("Status BMI  :", status)

except ValueError:
    print("Error! Masukkan angka yang valid, jangan dikosongkan.")
