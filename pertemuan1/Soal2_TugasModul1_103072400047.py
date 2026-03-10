def hitung_fibo(n):
    a, b = 1, 1
    for i in range(n - 1):
        a, b = b, a + b
    return a

def cetak_fibo(n):
    a, b = 1, 1
    print(f"Deret Fibonacci ({n} suku):")
    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
    print() 

jumlah_suku = int(input("Masukkan batas suku: "))

hasil_nilai = hitung_fibo(jumlah_suku)
print(f"Suku ke-{jumlah_suku} adalah: {hasil_nilai}")

cetak_fibo(jumlah_suku)