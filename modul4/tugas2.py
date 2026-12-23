import random

print("=== GAME TEBAK ANGKA ===")
print("Tebak angka antara 1 sampai 100")
print("Anda memiliki 5 kesempatan!")

angka_rahasia = random.randint(1, 100)
kesempatan = 5
menang = False

while kesempatan > 0:
    tebakan = int(input("\nMasukkan tebakan Anda: "))

    if tebakan < 1 or tebakan > 100:
        print("Masukkan angka antara 1-100!")
        continue

    if tebakan == angka_rahasia:
        print("SELAMAT! Tebakan Anda benar!")
        menang = True
        break

    elif tebakan > angka_rahasia:
        print("Terlalu Besar!")

    else:
        print("Terlalu Kecil!")

    kesempatan -= 1
    print("Sisa kesempatan:", kesempatan)

if not menang:
    print("\nKesempatan habis!")
    print("Angka rahasia adalah:", angka_rahasia)
    print("Anda kalah!")
