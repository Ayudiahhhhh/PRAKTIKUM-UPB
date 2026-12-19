raw_alamat = "   astanajapura, kab.cirebon   "

# Proses Sanitasi Teks
# .strip() => untuk menghapus/membersihkan spasi berlebih di awal dan akhir teks 
# .upper() => untuk mengubah huruf menjadi huruf kapital
# .title()=> untuk mengubah huruf pertama di setiap kata menjadi kapital
alamat_bersih = raw_alamat.strip().title()
alamat_kapital = raw_alamat.strip().upper()

print("HASIL SANITASI DATA:")
print(f"Alamat          : {alamat_bersih}")
print(f"Alamat Kapital  : {alamat_kapital}")
