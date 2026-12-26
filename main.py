from config import ORNEK_METINLER
from benzerlik import modeli_yukle, benzerlik_hesapla, isi_haritasi_kaydet


def main():
    model = modeli_yukle()
    benzerlik_matrisi = benzerlik_hesapla(model, ORNEK_METINLER)

    # Referans metne göre skorları yazdır
    print(f"\nReferans Metin (M1): {ORNEK_METINLER[0]}\n")
    for i, metin in enumerate(ORNEK_METINLER):
        skor = benzerlik_matrisi[0][i]
        print(f"M{i+1} | Skor: {skor:.4f} | Metin: {metin}")

    # Isı haritasını kaydet
    isi_haritasi_kaydet(benzerlik_matrisi, len(ORNEK_METINLER))


if __name__ == "__main__":
    main()
