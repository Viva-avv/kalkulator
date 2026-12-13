def format_hasil(operasi, kiri, kanan, hasil):
    return f"{kiri} {operasi} {kanan} = {hasil}"


def pangkat(a, b):
    return a ** b
# Penulis: Nur Aviva


def modulus(a, b):
    if b == 0:
        return "Error: modulus dengan nol"
    return a % b
