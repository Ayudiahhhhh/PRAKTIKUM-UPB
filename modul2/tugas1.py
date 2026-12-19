# latihan konversi satuan temperature
# konversi celsius ke satuan lain
print("\nPROGRAM KONVERSI TEMPERATUR\n")

celcius = float  (input('masukkan suhu    : '))
print("Suhu Celcius     :", celcius, "°C")

# reamur
reamur = (4/5) * celcius
print("Suhu Reamur      :", reamur, "°R")

# fahrenheit
fahrenheit = ((9/5) * celcius) + 32
print("Suhu Fahrenheit  :", fahrenheit, "°F")

# kelvin
kelvin = celcius + 273
print("Suhu Kelvin      :", kelvin, "°K")