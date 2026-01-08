from utils import clear, kendaraan_masuk, kendaraan_keluar, lihat_parkir

clear()

while True:
    print("====== Menu Utama ======")
    print("1. Kendaraan Masuk")
    print("2. Kendaraan Keluar")
    print("3. Lihat Parkir")
    print("4. Keluar")

    pilihan = input("Pilihan : ")

    if pilihan == "1":
        kendaraan_masuk()
    elif pilihan == "2":
        kendaraan_keluar()
    elif pilihan == "3":
        lihat_parkir()
    elif pilihan == "4":
        break
    else:
        print("Pilihan tidak valid")

    input("\nTekan ENTER untuk kembali ke menu...")
    clear()