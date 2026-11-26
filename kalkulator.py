from utilitas import format_hasil


def tambah(angka_pertama, angka_kedua):
    return angka_pertama + angka_kedua


if __name__ == "__main__":
    print("Kalkulator Sederhana")
    print(format_hasil("+", 2, 3, tambah(2, 3)))