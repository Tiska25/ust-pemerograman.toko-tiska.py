
# ==================================================
# PROGRAM KASIR & PEMECAH KEMBALIAN CERDAS
# ==================================================

# BAGIAN 1: IDENTITAS
print("\n" + "=" * 50)
print("          PROGRAM KASIR CERDAS")
print("               TOKO TISKA")
print("=" * 50)

nama_mahasiswa = "Tiska"
nim = "260305023"
nama_toko = "TOKO TISKA"
nama_pembeli = "LAURA"

print("Nama Mahasiswa :", nama_mahasiswa)
print("NIM             :", nim)
print("Nama Toko       :", nama_toko)
print("=" * 50)

# BAGIAN 2: INPUT BARANG PERTAMA
print("\nDATA BARANG PERTAMA")

nama_barang1 = "Kopi Susu Botol"
harga1 = float(input("Masukkan harga barang pertama: "))
qty1 = int(input("Masukkan jumlah barang pertama: "))

# BAGIAN 3: INPUT BARANG KEDUA
print("\nDATA BARANG KEDUA")

nama_barang2 = "Roti Cokelat Premium"
harga2 = float(input("Masukkan harga barang kedua: "))
qty2 = int(input("Masukkan jumlah barang kedua: "))

# BAGIAN 4: INPUT MEMBER DAN PEMBAYARAN
print("\nDATA PEMBELI")

status_member = input(
    "Apakah pembeli member? (ya/tidak): "
).lower()

bayar = float(input("Masukkan uang pembayaran: "))

# BAGIAN 5: PROSES PERHITUNGAN

# Menghitung subtotal
subtotal = (harga1 * qty1) + (harga2 * qty2)

# Menghitung PPN 11%
ppn = subtotal * 0.11

# Menghitung total pembayaran
total_bayar = subtotal + ppn

# Menentukan voucher dengan Boolean
dapat_voucher = (
    (total_bayar >= 100000)
    and (status_member == "ya")
)

# Menghitung uang kembalian
kembalian = int(bayar - total_bayar)

# BAGIAN 6: PEMECAHAN UANG KEMBALIAN

sisa = kembalian

lembar_50000 = sisa // 50000
sisa = sisa % 50000

lembar_20000 = sisa // 20000
sisa = sisa % 20000

lembar_10000 = sisa // 10000
sisa = sisa % 10000

lembar_5000 = sisa // 5000
sisa = sisa % 5000

lembar_2000 = sisa // 2000
sisa = sisa % 2000

lembar_1000 = sisa // 1000
sisa = sisa % 1000

# BAGIAN 7: FORMAT RUPIAH

subtotal_rp = f"Rp{subtotal:,.0f}".replace(",", ".")
ppn_rp = f"Rp{ppn:,.0f}".replace(",", ".")
total_rp = f"Rp{total_bayar:,.0f}".replace(",", ".")
bayar_rp = f"Rp{bayar:,.0f}".replace(",", ".")
kembalian_rp = f"Rp{kembalian:,}".replace(",", ".")

# BAGIAN 8: OUTPUT STRUK PEMBAYARAN

print("\n")
print("=" * 50)
print("              STRUK PEMBAYARAN")
print("                 TOKO TISKA")
print("=" * 50)

print("Nama Pembeli :", nama_pembeli)

print("-" * 50)
print("RINCIAN BARANG")

print(nama_barang1)
print(
    f"{harga1:,.0f} x {qty1} = "
    f"Rp{harga1 * qty1:,.0f}".replace(",", ".")
)

print("\n" + nama_barang2)
print(
    f"{harga2:,.0f} x {qty2} = "
    f"Rp{harga2 * qty2:,.0f}".replace(",", ".")
)

print("-" * 50)
print(f"Subtotal         : {subtotal_rp}")
print(f"PPN 11%          : {ppn_rp}")
print(f"TOTAL PEMBAYARAN : {total_rp}")

print("-" * 50)
print(f"Status Member    : {status_member}")
print(f"Voucher Belanja  : {dapat_voucher}")

print("-" * 50)
print(f"Uang Pembayaran  : {bayar_rp}")
print(f"Uang Kembalian   : {kembalian_rp}")

print("\nRINCIAN PECAHAN UANG")
print("-" * 50)

print(f"Rp50.000 : {lembar_50000} lembar")
print(f"Rp20.000 : {lembar_20000} lembar")
print(f"Rp10.000 : {lembar_10000} lembar")
print(f"Rp5.000  : {lembar_5000} lembar")
print(f"Rp2.000  : {lembar_2000} lembar")
print(f"Rp1.000  : {lembar_1000} lembar")

print(
    f"Sisa di bawah Rp1.000: Rp{sisa:,}".replace(",", ".")
)

print("=" * 50)
print("       TERIMA KASIH TELAH BERBELANJA")
print("                 TOKO TISKA")
print("=" * 50)
