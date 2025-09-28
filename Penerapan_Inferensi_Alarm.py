def check_inference(p, q):
    """
    Memeriksa apakah inferensi (p -> q) valid.
    Inferensi gagal hanya jika p (sensor gerak) True dan q (alarm berbunyi) False.
    """
    if p is True and q is False:
        return "Sistem gagal."
    else:
        return "Sistem berfungsi dengan baik."

def main():
    # Kasus 1: Sensor mendeteksi gerakan, tetapi alarm tidak berbunyi (inferensi gagal)
    sensor_gerak_1 = True
    alarm_berbunyi_1 = False
    result1 = check_inference(sensor_gerak_1, alarm_berbunyi_1)
    print(f"Sensor mendeteksi gerakan: {sensor_gerak_1}, Alarm berbunyi: {alarm_berbunyi_1}, Hasil: {result1}")

    # Kasus 2: Sensor mendeteksi gerakan dan alarm berbunyi (inferensi valid)
    sensor_gerak_2 = True
    alarm_berbunyi_2 = True
    result2 = check_inference(sensor_gerak_2, alarm_berbunyi_2)
    print(f"Sensor mendeteksi gerakan: {sensor_gerak_2}, Alarm berbunyi: {alarm_berbunyi_2}, Hasil: {result2}")
    
if __name__ == "__main__":
    main()