data = [12, 45, 5, 67, 32, 66, 78, 10, 17, 9]

# Bubble Sort descending (besar ke kecil)
for i in range(len(data) - 1):
    for j in range(len(data) - 1 - i):
        if data[j] < data[j + 1]:
            # tukar nilai
            data[j], data[j + 1] = data[j + 1], data[j]

print("Hasil pengurutan dari besar ke kecil:")
print(data)