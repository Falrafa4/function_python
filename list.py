# numbers = [90,80,70,40]

def hitung_rata_rata(nilai):
    return sum(nilai) / len(nilai)

# print(f"Total : {sum(numbers)}, Banyak Data: {len(numbers)}, Rata-rata Data: {str(rata_rata(numbers))}")

def cek_predikat(rata_rata):
    if rata_rata >= 85:
        return "A"
    elif rata_rata >= 70:
        return "B"
    elif rata_rata >= 55:
        return "C"
    else:
        return "D"
    
def cetak_hasil(nama, nilai):
    rata = hitung_rata_rata(nilai)
    predikat = cek_predikat(rata)

    print(f"Nama: {nama}")
    print(f"Rata-rata: {rata}")
    print(f"Predikat: {predikat}")
    print("-" * 30)

cetak_hasil("Naufal", [90,85,70,90])
