def isKabisat(tahun):
    if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
        return True
    else:
        return False

tahun_cek = int(input("Masukkan angka tahun: "))
if isKabisat(tahun_cek):
    print(f"Tahun {tahun_cek} adalah tahun kabisat.")
else:
    print(f"Tahun {tahun_cek} bukan tahun kabisat.")