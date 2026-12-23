
# Daftar email peserta seminar
email_peserta_seminar = [
    "aisyah@gmail.com",
    "bima@gmail.com",
    "citra@gmail.com",
    "aisyah@gmail.com",
    "dewa@gmail.com",
    "bima@gmail.com",
    "ehsan@gmail.com"
]
# Konversi List menjadi Set (menghapus duplikasi)
email_unik = set(email_peserta_seminar)

# Mengurutkan kembali secara alfabetis
email_urut = sorted(email_unik)

print("=" * 52)
print("\tDaftar email peserta setelah deduplikasi:")
print("=" * 52)
#f"- => biar ada point 
for email in email_urut:
   print(f"-{email}")
print(f"Total Email Awal:", len(email_peserta_seminar))
print(f"Jumlah peserta unik:", len(email_urut))
print("=" * 52)