# ==========================================
# PROYEK MINI UTS PEMROGRAMAN DASAR
# APLIKASI KASIR DAN PEMECAH KEMBALIAN
# ==========================================

# IDENTITAS MAHASISWA
print("====================================")
print("       APLIKASI KASIR TISKA")
print("====================================")
print("Nama       : Tiska")
print("NIM        : 260305023")
print("Nama Toko  : TOKO TISKA")
print("====================================")

# INPUT DATA PEMBELI
nama = input("Laura       : ")

# INPUT BARANG PERTAMA
print("\n--- ---")
barang1 = input("Novel santri pilihab Bunda        : ")
harga1 = int(input("100.000       : "))
jumlah1 = int(input("satu     : "))

# INPUT BARANG KEDUA
print("\n--- BARANG KEDUA ---")
barang2 = input("pulpen     : ")
harga2 = int(input("20.000       : "))
jumlah2 = int(input("dua     : "))

# INPUT STATUS MEMBER DAN UANG BAYAR
print("\n--- DATA PEMBAYARAN ---")
status_member = input("ya: ")
uang_bayar = int(input("Uang 200.000        : "))

# PROSES PERHITUNGAN
subtotal = (harga1 * jumlah1) + (harga2 * jumlah2)

ppn = subtotal * 0.11

total_bayar = subtotal + ppn

# CEK KELAYAKAN VOUCHER
dapat_voucher = (total_bayar >= 100000) and (status_member.lower() == "ya")

# MENGHITUNG KEMBALIAN
kembalian = int(uang_bayar - total_bayar)

# MEMECAH UANG KEMBALIAN
pecahan_50000 = kembalian // 50000
sisa = kembalian % 50000

pecahan_20000 = sisa // 20000
sisa = sisa % 20000

pecahan_10000 = sisa // 10000
sisa = sisa % 10000

pecahan_5000 = sisa // 5000
sisa = sisa % 5000

pecahan_2000 = sisa // 2000
sisa = sisa % 2000

pecahan_1000 = sisa // 1000
sisa = sisa % 1000

# FORMAT RUPIAH
format_subtotal = f"{subtotal:,.0f}".replace(",", ".")
format_ppn = f"{ppn:,.0f}".replace(",", ".")
format_total = f"{total_bayar:,.0f}".replace(",", ".")
format_bayar = f"{uang_bayar:,.0f}".replace(",", ".")
format_kembalian = f"{kembalian:,.0f}".replace(",", ".")

# OUTPUT STRUK BELANJA
print("\n")
print("====================================")
print("          STRUK PEMBAYARAN")
print("             TOKO TISKA")
print("====================================")
print("Nama Pembeli :", nama)
print("------------------------------------")

print("Barang 1     :", barang1)
print("Harga        : Rp", harga1)
print("Jumlah       :", jumlah1)

print("------------------------------------")

print("Barang 2     :", barang2)
print("Harga        : Rp", harga2)
print("Jumlah       :", jumlah2)

print("------------------------------------")
print("Subtotal     : Rp", format_subtotal)
print("PPN 11%      : Rp", format_ppn)
print("Total Bayar  : Rp", format_total)
print("Uang Bayar   : Rp", format_bayar)
print("Kembalian    : Rp", format_kembalian)

print("------------------------------------")
print("STATUS VOUCHER")

print("Dapat Voucher:", dapat_voucher)

print("------------------------------------")
print("RINCIAN PECAHAN UANG KEMBALIAN")

print("Rp50.000 :", pecahan_50000, "lembar")
print("Rp20.000 :", pecahan_20000, "lembar")
print("Rp10.000 :", pecahan_10000, "lembar")
print("Rp5.000  :", pecahan_5000, "lembar")
print("Rp2.000  :", pecahan_2000, "lembar")
print("Rp1.000  :", pecahan_1000, "lembar")

print("------------------------------------")
print("       TERIMA KASIH")
print("       TOKO TISKA")
print("====================================")