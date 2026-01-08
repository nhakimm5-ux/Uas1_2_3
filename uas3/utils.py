import os

parkiran = []


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def kendaraan_masuk():
    plat = input("Plat : ")
    jenis = input("Jenis : ")
    merk = input("Merk : ")

    data = {
        "plat": plat,
        "jenis": jenis,
        "merk": merk
    }

    parkiran.append(data)
    print("berhasil menambahkan kendaraan")


def kendaraan_keluar():
    if len(parkiran) == 0:
        print("Parkiran kosong")
        return

    plat = input("Plat Kendaraan : ")

    for kendaraan in parkiran:
        if kendaraan["plat"] == plat:
            parkiran.remove(kendaraan)
            print(
                f"Kendaraan Keluar {kendaraan['plat']} "
                f"{kendaraan['jenis']} {kendaraan['merk']}"
            )
            return

    print("Kendaraan tidak ditemukan")


def lihat_parkir():
    if len(parkiran) == 0:
        print("Parkiran kosong")
    else:
        print("Daftar Parkir :")
        for i, k in enumerate(parkiran, start=1):
            print(f"{i}. {k['plat']}")