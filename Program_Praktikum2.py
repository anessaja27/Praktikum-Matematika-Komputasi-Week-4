def converse(p, q):
    """Menghitung dan menampilkan hasil Converse (q -> p)."""
    hasil = q <= p  
    print(f"Hasil Converse: ({q} -> {p}) adalah {hasil}")
    return hasil

def inverse(p, q):
    """Menghitung dan menampilkan hasil Inverse (~p -> ~q)."""
    not_p = not p
    not_q = not q
    hasil = not_p <= not_q
    print(f"Hasil Inverse: (~{p} -> ~{q}) adalah {hasil}")
    return hasil

def contrapositive(p, q):
    """Menghitung dan menampilkan hasil Contrapositive (~q -> ~p)."""
    not_p = not p 
    not_q = not q
    hasil = not_q <= not_p
    print(f"Hasil Kontraposisi: (~{q} -> ~{p}) adalah {hasil}")
    return hasil

def main():
    """Fungsi utama untuk menjalankan program praktikum."""
    print("=== Tugas Praktikum Proposisi Logika ===")
    
    
    try:
        input_p = input("Masukkan nilai boolean untuk p (True/False): ").strip().lower()
        p = input_p == 'true'
        
        input_q = input("Masukkan nilai boolean untuk q (True/False): ").strip().lower()
        q = input_q == 'true'
        
        print(f"\nNilai yang Anda masukkan: p = {p}, q = {q}")
    except ValueError:
        print("Input tidak valid. Harap masukkan 'True' atau 'False'.")
        return

    print("\nMenghitung varian implikasi:")
    
    
    hasil_converse = converse(p, q)
    hasil_inverse = inverse(p, q)
    hasil_contrapositive = contrapositive(p, q)

    print("\n--- Analisis Hasil ---")
    print(f"Proposisi awal (p -> q) dengan p={p} dan q={q} adalah {p <= q}") 
    print(f"Hasil Converse: {hasil_converse}")
    print(f"Hasil Inverse: {hasil_inverse}")
    print(f"Hasil Kontraposisi: {hasil_contrapositive}")
    
if __name__ == "__main__":
    main()