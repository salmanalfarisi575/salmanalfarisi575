import numpy as np

print("--- PROGRAM DATA MAHASISWA ---")
n = int(input("Jumlah mahasiswa: "))

nama = np.array([], dtype='U50')
nim = np.array([], dtype='U15')
nilai = np.array([], dtype=float)
tahun = np.array([], dtype=int)

for i in range(n):
    print(f"\nData ke-{i+1}:")
    nama = np.append(nama, input("Nama : "))
    nim = np.append(nim, input("NIM  : "))
    nilai = np.append(nilai, float(input("Nilai: ")))
    tahun = np.append(tahun, int(input("Tahun: ")))

print("\nDAFTAR MAHASISWA:")
for i in range(n):
    print(f"{nama[i]} | {nim[i]} | {nilai[i]} | {tahun[i]}")

print(f"\nNilai Tertinggi: {np.max(nilai)}")
print(f"\nNilai Terendah : {np.min(nilai)}")
print(f"Rata-rata Nilai: {np.mean(nilai):.2f}")

cari = input("\nCari Nama/NIM: ")
mask = (nama == cari) | (nim == cari)

if np.any(mask):
    print("Data Ditemukan:")
    print(f"Nama: {nama[mask][0]}, NIM: {nim[mask][0]}, Nilai: {nilai[mask][0]}")
else:
    print("Data tidak ditemukan.")