# LATIHAN MANDIRI 3
# Pengurutan dulu, lalu pencarian elemen

n = int(input("Masukkan jumlah data: "))

data = []
for i in range(n):
    nilai = int(input(f"Masukkan data ke-{i+1}: "))
    data.append(nilai)

print("\nData sebelum diurutkan :", data)

# Bubble Sort ascending
for i in range(len(data) - 1):
    for j in range(len(data) - i - 1):
        if data[j] > data[j + 1]:
            data[j], data[j + 1] = data[j + 1], data[j]

print("Data setelah diurutkan :", data)

# Pencarian
cari = int(input("\nMasukkan nilai yang ingin dicari: "))

found = False
posisi = -1

for i in range(len(data)):
    if data[i] == cari:
        found = True
        posisi = i
        break

if found:
    print(f"Nilai {cari} ditemukan pada indeks ke-{posisi} (setelah diurutkan)")
else:
    print(f"Nilai {cari} TIDAK ditemukan dalam data")
