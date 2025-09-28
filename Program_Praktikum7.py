
def get_students(course_name):
    students_input = input(f"Masukkan nama mahasiswa untuk kelas '{course_name}' (pisahkan dengan koma): ")
    return set(name.strip() for name in students_input.split(','))

matkom = get_students("Matematika Komputasi")
strukdat = get_students("Struktur Data")

both_classes = matkom.intersection(strukdat)
print(f"\nMahasiswa yang hadir di kedua kelas: {both_classes}")

one_class_only = matkom.symmetric_difference(strukdat)
print(f"Mahasiswa yang hanya hadir di salah satu kelas: {one_class_only}")

total_students = matkom.union(strukdat)
print(f"Total mahasiswa yang hadir di setidaknya salah satu kelas: {len(total_students)}")

print("\n====================================================================================\n")

print("Langkah 2: Analisis Empat Kelas")

algoritma = get_students("Algoritma")
basis_data = get_students("Basis Data")

all_students_matkom_strukdat = matkom.union(strukdat)
all_students_algo_basisdata = algoritma.union(basis_data)

intersection_all = all_students_matkom_strukdat.intersection(all_students_algo_basisdata)
print(f"\nMahasiswa yang hadir di Matkom/Strukdat DAN Algo/Basis Data: {intersection_all}")

symmetric_difference_all = all_students_matkom_strukdat.symmetric_difference(all_students_algo_basisdata)
print(f"Mahasiswa yang hanya hadir di Matkom/Strukdat ATAU Algo/Basis Data: {symmetric_difference_all}")

total_all = all_students_matkom_strukdat.union(all_students_algo_basisdata)
print(f"Total mahasiswa unik dari keempat kelas: {len(total_all)}")

print("\n====================================================================================\n")

print("Langkah 3: Analisis Tiga Kelas dan Cek Himpunan")

all_three_classes = matkom.intersection(strukdat).intersection(algoritma)
print(f"\nMahasiswa yang hadir di semua kelas: {all_three_classes}")

one_of_three_classes = matkom.symmetric_difference(strukdat).symmetric_difference(algoritma)
print(f"Mahasiswa yang hanya hadir di salah satu dari tiga kelas: {one_of_three_classes}")

total_three_classes = matkom.union(strukdat).union(algoritma)
print(f"Total mahasiswa yang hadir di setidaknya salah satu dari tiga kelas: {len(total_three_classes)}")

is_subset = matkom.issubset(strukdat)
if is_subset:
    print("\nSemua mahasiswa yang hadir di Matkom juga hadir di Strukdat.")
else:
    print("\nTidak semua mahasiswa yang hadir di Matkom juga hadir di Strukdat.")

is_equal_len = (len(matkom) == len(strukdat) and len(strukdat) == len(algoritma))
if is_equal_len:
    print("Jumlah mahasiswa yang hadir di ketiga kelas sama.")
else:
    print("Jumlah mahasiswa yang hadir di ketiga kelas berbeda.")