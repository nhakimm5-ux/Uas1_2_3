from utils import (
    clear,
    tambah_antrian,
    panggil_antrian,
    lihat_antrian
)

clear()

while True:
    print("====== Menu Utama ======")
    print("1. Tambah Antrian")
    print("2. Panggil Antrian")
    print("3. Lihat Antrian")
    print("4. Keluar")

    pilihan = input("Pilihan : ")

    if pilihan == "1":
        tambah_antrian()
    elif pilihan == "2":
        panggil_antrian()
    elif pilihan == "3":
        lihat_antrian()
    elif pilihan == "4":
        clear()
        print("Program selesai.")
        break
    else:
        print("Pilihan tidak valid")
        input("\nTekan ENTER untuk kembali ke menu...")
        clear()
