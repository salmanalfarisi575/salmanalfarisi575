import numpy as np

print("--- SISTEM INVENTARIS GUDANG ---")
n = int(input("Jumlah jenis barang: "))

nama_brg = np.array([], dtype='U50')
kode_brg = np.array([], dtype='U10')
jumlah = np.array([], dtype=int)
harga = np.array([], dtype=float)

for i in range(n):
    print(f"\nBarang ke-{i+1}:")
    nama_brg = np.append(nama_brg, input("Nama Barang: "))
    kode_brg = np.append(kode_brg, input("Kode Barang: "))
    jumlah = np.append(jumlah, int(input("Jumlah     : ")))
    harga = np.append(harga, float(input("Harga/Unit : ")))

total_per_item = jumlah * harga
total_seluruh = np.sum(total_per_item)

print("\n--- LAPORAN STOK ---")
for i in range(n):
    print(f"{kode_brg[i]} - {nama_brg[i]}: {jumlah[i]} unit x {harga[i]}")

print(f"\nTOTAL NILAI INVENTARIS: Rp {total_seluruh:,.2f}")

cari = input("\nMasukkan Nama/Kode Barang: ")
index = (nama_brg == cari) | (kode_brg == cari)

if np.any(index):
    print("Detail Barang:")
    print(f"Nama: {nama_brg[index][0]}, Kode: {kode_brg[index][0]}, Stok: {jumlah[index][0]}")
else:
    print("Barang tidak ditemukan.")