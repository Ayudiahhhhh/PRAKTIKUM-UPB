print("================================")
print("    MENU ADMINISTRASI SERVER")
print("================================")
print("1. Cek Penggunaan Memori")
print("2. Cek Penyimpanan Disk")
print("3. Restart Apache")
print("================================")

pilihan = input("Masukkan pilihan menu: ")

match pilihan:
    case "1":
        print("\n=== CEK PENGGUNAAN MEMORI ===")
        print("Memeriksa penggunaan RAM server...")
        print("Silakan jalankan perintah: free -h")

    case "2":
        print("\n=== CEK PENYIMPANAN DISK ===")
        print("Memeriksa kapasitas penyimpanan...")
        print("Silakan jalankan perintah: df -h")

    case "3":
        print("\n=== RESTART APACHE ===")
        print("Permintaan restart Apache dipilih.")
        print("Perintah administrasi: sudo systemctl restart apache2")
        print("Restart belum dijalankan oleh program ini.")

    case _:
        print("\nPilihan tidak valid!")
        print("Silakan masukkan pilihan 1, 2, atau 3.")

print("\nProgram selesai.")

