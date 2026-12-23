
# Fungsi Konversi Suhu
def suhu_fahrenheit(c: float) -> float:
    return round((c * 9/5) + 32, 2)

def suhu_kelvin(c: float) -> float:
    return round(c + 273.15, 2)

# Fungsi Konversi Panjang
def meter_kaki(m: float) -> float:
    return round(m * 3.28084, 2)

def meter_inci(m: float) -> float:
    return round(m * 39.3701, 2)

# Data Input
celsius = 30.0
meter = 10.0

# Proses Konversi
f = suhu_fahrenheit(celsius)
k = suhu_kelvin(celsius)
ft = meter_kaki(meter)
inc = meter_inci(meter)

# Output
print("=" * 48)
print("       MODUL KONVERTER SATUAN UPB       ")
print("=" * 48)
print(f"Suhu Celsius    : {celsius} °C")
print(f"Fahrenheit      : {f} °F")
print(f"Kelvin          : {k} K")
print("-" * 48)
print(f"Panjang Meter   : {meter} m")
print(f"Kaki (Feet)     : {ft} ft")
print(f"Inci (Inch)     : {inc} in")
print("=" * 48)
