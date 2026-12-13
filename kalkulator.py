# Format tampilan dipisahkan dari logika hitung.
from utilitas import format_hasil, pangkat, modulus


def tambah(angka_pertama, angka_kedua):
    return angka_pertama + angka_kedua


def kurang(kiri, kanan):
    return kiri - kanan


def kali(kiri, kanan):
    return kiri * kanan


def bagi(kiri, kanan):
    if kanan == 0:
        return "Error: pembagian dengan nol"
    return round(kiri / kanan, 2)


def akar(a):
    if a < 0:
        return "Error: akar bilangan negatif"
    return round(a ** 0.5, 2)


def maksimum(a, b):
    return max(a, b)


if __name__ == "__main__":
    # Contoh ini hanya tampil saat program dijalankan langsung.
    print("Kalkulator Praktikum")
    print(format_hasil("+", 2, 3, tambah(2, 3)))
    print(format_hasil("-", 7, 4, kurang(7, 4)))
    print(format_hasil("x", 6, 7, kali(6, 7)))
    print(format_hasil(":", 8, 2, bagi(8, 2)))
    print(f"maksimum(3, 7) = {maksimum(3, 7)}")
    print(format_hasil("^", 2, 10, pangkat(2, 10)))
    print(format_hasil("%", 17, 5, modulus(17, 5)))
    print("akar 16 =", akar(16))
