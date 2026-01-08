import os

antrian = []

def clear():
    os.system('cls' if os.name == 'nt' else 'clear')

def pause_clear():
    input("\nTekan ENTER untuk kembali ke menu...")
    clear()

def tambah_antrian():
    nama = input("Nama : ")
    antrian.append(nama)
    print(f"{nama} berhasil ditambahkan ke antrian")
    pause_clear()

def panggil_antrian():
    if not antrian:
        print("Antrian kosong")
    else:
        panggil = antrian.pop(0)
        print(f"Memanggil : {panggil}")
    pause_clear()

def lihat_antrian():
    if not antrian:
        print("Antrian kosong")
    else:
        print("Daftar Antrian:")
        for i, nama in enumerate(antrian, start=1):
            print(f"{i}. {nama}")
    pause_clear()
