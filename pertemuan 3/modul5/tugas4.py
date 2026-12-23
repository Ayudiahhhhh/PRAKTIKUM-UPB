
# Data seluruh workstation laboratorium
seluruh_pc = {
    "PC-01",
    "PC-02",
    "PC-03",
    "PC-04",
    "PC-05",
    "PC-06",
    "PC-07"
}

# Data workstation yang sudah terpasang compiler Python
sudah_terpasang = {
    "PC-01",
    "PC-02",
    "PC-04",
    "PC-06"
}

# Selisih himpunan
belum_terpasang = seluruh_pc - sudah_terpasang

print("=== INVENTARIS SOFTWARE LAB UPB ===")
print(f"Seluruh PC       : {seluruh_pc}")
print(f"Sudah Terpasang  : {sudah_terpasang}")

print("\n" + "=" * 48)
print("       HASIL PEMERIKSAAN WORKSTATION")
print("=" * 48)

print(f"Belum Terpasang  : {sorted(belum_terpasang)}")
print(f"Jumlah Belum     : {len(belum_terpasang)} Unit")

print("=" * 48)
