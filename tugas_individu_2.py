# TUGAS INDIVIDU 2
# Implementasi Bubble Sort & Linear Search pada data nilai

print("=== PROGRAM PENGOLAHAN NILAI MAHASISWA ===")

# 1. Input data nilai
n = int(input("Masukkan jumlah nilai mahasiswa: "))

nilai = []
for i in range(n):
    x = int(input(f"Masukkan nilai ke-{i+1}: "))
    nilai.append(x)

print("\nData nilai sebelum diurutkan:", nilai)

# 2. Pengurutan dengan Bubble Sort (ascending)
for i in range(len(nilai) - 1):
    for j in range(len(nilai) - i - 1):
        if nilai[j] > nilai[j + 1]:
            nilai[j], nilai[j + 1] = nilai[j + 1], nilai[j]

print("Data nilai setelah diurutkan (ascending):", nilai)

# 3. Input nilai yang ingin dicari
target = int(input("\nMasukkan nilai yang ingin dicari: "))

# 4. Pencarian dengan Linear Search
ditemukan = False
posisi = []

for i in range(len(nilai)):
    if nilai[i] == target:
        ditemukan = True
        posisi.append(i)

# 5. Tampilkan hasil lengkap
print("\n=== HASIL PENCARIAN ===")
print("Nilai yang dicari :", target)

if ditemukan:
    print("Status          : DITEMUKAN")
    print("Muncul pada indeks ke:", posisi)
    print("Jumlah kemunculan   :", len(posisi))
else:
    print("Status          : TIDAK DITEMUKAN")

print("\n=== RINGKASAN ===")
print("Jumlah data     :", len(nilai))
print("Nilai minimum   :", nilai[0])
print("Nilai maksimum  :", nilai[-1])
print("Nilai terurut   :", nilai)
