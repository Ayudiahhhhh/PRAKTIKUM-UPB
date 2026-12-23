
# Data nilai mahasiswa
data_mahasiswa = {
    "230101": {
        "nama": "Ahmad",
        "skor": 85
    },
    "230102": {
        "nama": "Budi",
        "skor": 90
    },
    "230103": {
        "nama": "Citra",
        "skor": 78
    },
    "230104": {
        "nama": "Dimas",
        "skor": 95
    }
}

print("=" * 55)
print("          TRANSKRIP NILAI MAHASISWA UPB")
print("=" * 55)

total = 0

for nim, data in data_mahasiswa.items():
    skor = data["skor"]
    bobot = round((skor / 100) * 4.0, 2)

    total += skor

    print(f"NIM       : {nim}")
    print(f"Nama      : {data['nama']}")
    print(f"Skor      : {skor}")
    print(f"Bobot     : {bobot:.2f} / 4.00")
    print("-" * 55)

rerata = total / len(data_mahasiswa)

print(f"Total Mahasiswa : {len(data_mahasiswa)}")
print(f"Rata-rata Skor  : {rerata:.2f}")
print("=" * 55)
