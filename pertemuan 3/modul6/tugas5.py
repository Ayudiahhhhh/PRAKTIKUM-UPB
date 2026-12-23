
# Fungsi Validasi Password
def validasi_password(password: str) -> tuple[bool, list[str]]:
    syarat = []

    # Pemeriksaan panjang karakter
    if len(password) >= 8:
        syarat.append("Panjang minimal 8 karakter")
    
    # Pemeriksaan huruf besar
    if any(h.isupper() for h in password):
        syarat.append("Memiliki huruf besar")

    # Pemeriksaan angka
    if any(h.isdigit() for h in password):
        syarat.append("Memiliki angka")

    # Pemeriksaan karakter khusus
    if any(not h.isalnum() for h in password):
        syarat.append("Memiliki karakter khusus")

    # Menentukan hasil validasi
    valid = len(syarat) == 4

    return valid, syarat


# Data Password Pengguna
password = "UPB2026@"

# Memanggil Fungsi
status, hasil = validasi_password(password)

print("=" * 48)
print("       SISTEM VALIDASI KREDENSIAL UPB")
print("=" * 48)
print(f"Password : {password}")
print("-" * 48)

print("HASIL PEMERIKSAAN:")

if len(password) >= 8:
    print("[OK] Panjang minimal 8 karakter")
else:
    print("[GAGAL] Panjang minimal 8 karakter")

if any(h.isupper() for h in password):
    print("[OK] Memiliki huruf besar")
else:
    print("[GAGAL] Memiliki huruf besar")

if any(h.isdigit() for h in password):
    print("[OK] Memiliki angka")
else:
    print("[GAGAL] Memiliki angka")

if any(not h.isalnum() for h in password):
    print("[OK] Memiliki karakter khusus")
else:
    print("[GAGAL] Memiliki karakter khusus")

print("-" * 48)

if status:
    print("STATUS : PASSWORD VALID")
else:
    print("STATUS : PASSWORD TIDAK VALID")

print("=" * 48)
