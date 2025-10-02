def calculator(a, b, operation):
    if operation == "tambah":
        return a + b
    elif operation == "kurang":
        return a - b
    elif operation == "kali":
        return a * b
    elif operation == "bagi":
        return a / b

a = int(input("Masukkan angka pertama: "))
b = int(input("Masukkan angka kedua: "))
operation = input("Masukkan Operasi (tambah, kurang, kali, bagi): ")

print(f"Jawabannya: {str(calculator(a, b, operation))}")