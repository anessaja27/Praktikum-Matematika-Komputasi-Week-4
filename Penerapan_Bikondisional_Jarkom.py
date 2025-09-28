def check_synchronization(p, q):
    """
    Memeriksa apakah dua perangkat (p dan q) berfungsi secara sinkron.
    Menggunakan konsep bikondisional: (p AND q) OR (NOT p AND NOT q).
    """
    # Bikondisional (p <-> q) bernilai True jika p dan q memiliki nilai yang sama.
    is_synchronized = (p == q)
    if is_synchronized:
        return "Perangkat berfungsi dengan baik."
    else:
        return "Perangkat tidak sinkron."

def main():
    # Kasus 1: Salah satu perangkat menyala dan yang lainnya mati
    p1 = True
    q1 = False
    result1 = check_synchronization(p1, q1)
    print(f"Perangkat A: {p1}, Perangkat B: {q1}, Hasil: {result1}")

    # Kasus 2: Kedua perangkat menyala
    p2 = True
    q2 = True
    result2 = check_synchronization(p2, q2)
    print(f"Perangkat A: {p2}, Perangkat B: {q2}, Hasil: {result2}")

if __name__ == "__main__":
    main()