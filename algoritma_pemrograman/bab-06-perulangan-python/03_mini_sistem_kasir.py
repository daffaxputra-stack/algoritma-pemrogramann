x = 3
z = 3

total_belanja = 0
jumlah_transaksi = 0
persen_diskon = 5 + x
batas_diskon = 50000 + z * 1000

print("===PARAMETER DISKON===")
print("persen diskon: ", persen_diskon, "%")
print("batas diskon: Rp ", batas_diskon)

print("===DAFTAR MENU===")
print("1. Nasi Goreng - Rp 12.000")
print("2. Mie Goreng - Rp 10.000")
print("3. Es Teh - Rp 3.000")
print("4. Es Jeruk - Rp 5.000")
print("0. Selesai")
print("-" * 30)

while True:
    pilihan = int(input("Pilih menu: "))

    if pilihan == 0:
        break
    elif pilihan == 1:
        harga = 12000
    elif pilihan == 2:
        harga = 10000
    elif pilihan == 3:
        harga = 3000
    elif pilihan == 4:
        harga = 5000
    else:
        print("Pilihan tidak valid. Silahkan pilih kode menu yang tersedia")
        continue

    jumlah = int(input("Masukkan jumlah pembelian: "))
    if jumlah < 1:
        print("Jumlah pembelian minimal 1! Transaksi dibatalkan")
        continue

    subtotal = harga * jumlah
    total_belanja += subtotal
    jumlah_transaksi += 1
    print(f"Subtotal: Rp {subtotal}")

if total_belanja >= batas_diskon:
    diskon = (total_belanja * persen_diskon) // 100
else:
    diskon = 0

total_bayar = total_belanja - diskon

print("=== NOTA PEMBAYARAN ===")
print(f"Jumlah Transaksi            : {jumlah_transaksi}")
print(f"Total Sebelum Diskon        : Rp {total_belanja}")
print(f"Diskon ({persen_diskon}%)   : Rp {diskon}")
print(f"Total Bayar                 : Rp {total_bayar}")
print("Terimakasihh telah berbelanja!!") 