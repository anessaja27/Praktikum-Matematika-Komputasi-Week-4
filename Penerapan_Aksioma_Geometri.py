def check_triangle(sudut1, sudut2, sudut3):
    """
    Memeriksa apakah sebuah segitiga adalah segitiga siku-siku
    berdasarkan nilai ketiga sudutnya.
    """
    # Aksioma: Total sudut dalam segitiga adalah 180 derajat
    if (sudut1 + sudut2 + sudut3) != 180:
        return f"Sudut 1: {sudut1}, Sudut 2: {sudut2}, Sudut 3: {sudut3}, Kesimpulan: Ini bukan segitiga."

    # Teorema/Corollary: Segitiga siku-siku memiliki sudut 90 derajat
    if sudut1 == 90 or sudut2 == 90 or sudut3 == 90:
        return f"Sudut 1: {sudut1}, Sudut 2: {sudut2}, Sudut 3: {sudut3}, Kesimpulan: Ini adalah segitiga siku-siku."
    else:
        return f"Sudut 1: {sudut1}, Sudut 2: {sudut2}, Sudut 3: {sudut3}, Kesimpulan: Ini bukan segitiga siku-siku."

def main():
    # Kasus 1: Segitiga siku-siku
    print(check_triangle(90, 60, 30))

    # Kasus 2: Segitiga sama sisi (bukan siku-siku)
    print(check_triangle(60, 60, 60))

if __name__ == "__main__":
    main()