# LATIHAN MANDIRI 2
# Program pengurutan input pengguna (Bubble Sort)

n = int(input("Masukkan jumlah data: "))

data = []
for i in range(n):
    nilai = int(input(f"Masukkan data ke-{i+1}: "))
    data.append(nilai)

print("Data sebelum diurutkan :", data)

# Bubble Sort ascending
for i in range(len(data) - 1):
    for j in range(len(data) - i - 1):
        if data[j] > data[j + 1]:
            # tukar posisi
            data[j], data[j + 1] = data[j + 1], data[j]

print("Data setelah diurutkan :", data)
