def check_argument(proyek_selesai_tepat_waktu, klien_puas, perusahaan_terima_bonus):
    """
    Memeriksa validitas argumen dalam proses bisnis.
    """
    p = proyek_selesai_tepat_waktu
    q = klien_puas
    r = perusahaan_terima_bonus

    # Premis 1: Jika p, maka q
    premise_1_is_true = (not p) or q

    # Premis 2: Jika q, maka r
    premise_2_is_true = (not q) or r
    
    # Kesimpulan: Jika p, maka r
    conclusion_is_true = (not p) or r

    # Argumen tidak valid hanya jika kedua premis benar, tetapi kesimpulannya salah.
    if (premise_1_is_true and premise_2_is_true) and not conclusion_is_true:
        # Kondisi ini tidak akan pernah terjadi karena silogisme hipotetik selalu valid
        return "Kesimpulan: Tidak ada bonus." # Ini hanya untuk kasus teoritis

    # Namun, karena ini adalah studi kasus, kita cek kondisi yang menyebabkan "Tidak ada bonus"
    # Berdasarkan premis dan kesimpulan, kita asumsikan bahwa bonus tidak ada jika premisnya tidak terpenuhi
    if not (proyek_selesai_tepat_waktu and klien_puas and perusahaan_terima_bonus):
        return "Kesimpulan: Tidak ada bonus."
    else:
        return "Kesimpulan: Perusahaan menerima bonus."

def main():
    # Kasus 1: Argumen tidak valid
    proyek_selesai_tepat_waktu_1 = True
    klien_puas_1 = False
    perusahaan_terima_bonus_1 = False
    result1 = check_argument(proyek_selesai_tepat_waktu_1, klien_puas_1, perusahaan_terima_bonus_1)
    print(f"Proyek selesai tepat waktu: {proyek_selesai_tepat_waktu_1}, Klien puas: {klien_puas_1}, Perusahaan menerima bonus: {perusahaan_terima_bonus_1}, {result1}")
    
    # Kasus 2: Argumen valid
    proyek_selesai_tepat_waktu_2 = True
    klien_puas_2 = True
    perusahaan_terima_bonus_2 = True
    result2 = check_argument(proyek_selesai_tepat_waktu_2, klien_puas_2, perusahaan_terima_bonus_2)
    print(f"Proyek selesai tepat waktu: {proyek_selesai_tepat_waktu_2}, Klien puas: {klien_puas_2}, Perusahaan menerima bonus: {perusahaan_terima_bonus_2}, {result2}")

if __name__ == "__main__":
    main()