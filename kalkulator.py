# Format tampilan dipisahkan dari logika hitung.
from utilitas import format_hasil


def tambah(angka_pertama, angka_kedua):
    return angka_pertama + angka_kedua


if __name__ == "__main__":
    # Contoh ini hanya tampil saat program dijalankan langsung.
    print("Kalkulator Sederhana")
    print(format_hasil("+", 2, 3, tambah(2, 3)))