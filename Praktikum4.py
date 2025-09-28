print("\n")
print("=== Himpunan ===")
# Deklarasi himpunan dengan kurung kurawal
himpunan_a = {1, 2, 3, 4}

# Deklarasi himpunan dengan fungsi set()
himpunan_b = set([2, 3, 4, 5])
print(himpunan_a)
print(himpunan_b)
print("================\n")

print("=== Kardinalitas Himpunan ===")
himpunan_a = {1, 2, 3, 4}
print("Kardinalitas himpunan A:", len(himpunan_a))
print("=============================\n")

print("=== Himpunan Kosong ===")
himpunan_kosong = set()
print("Himpunan kosong:", himpunan_kosong)
print("=======================\n")

print("=== Sub Himpunan ===")
himpunan_a = {1, 2, 3}
himpunan_b = {1, 2, 3, 4, 5}

print(himpunan_a.issubset(himpunan_b)) # Output: True
print("====================\n")

print("=== Himpunan Sama ===")
himpunan_a = {1, 2, 3}
himpunan_b = {3, 2, 1}

print(himpunan_a == himpunan_b) # Output: True
print("=====================")
print("\n")