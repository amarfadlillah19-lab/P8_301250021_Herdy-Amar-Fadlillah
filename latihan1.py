# LATIHAN MANDIRI 1
# Program pencarian elemen dalam list (Linear Search)

data = [10, 25, 30, 45, 60]
print("Data:", data)

cari = int(input("Masukkan angka yang ingin dicari: "))

found = False
posisi = -1

for i in range(len(data)):
    if data[i] == cari:
        found = True
        posisi = i
        break  # berhenti kalau sudah ketemu

if found:
    print(f"Angka {cari} ditemukan pada indeks ke-{posisi}")
else:
    print(f"Angka {cari} TIDAK ditemukan dalam list")
