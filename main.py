kelimeler = []

def kelime_ekle():
    ingilizce = input("İngilizce kelime: ").strip()
    turkce = input("Türkçe anlamı: ").strip()

    if ingilizce == "" or turkce == "":
        print("Hata: Boş değer girilemez!")
        return

    kelimeler.append({
        "ingilizce": ingilizce,
        "turkce": turkce
    })

    print("Kelime başarıyla eklendi.")


def kelimeleri_listele():
    if len(kelimeler) == 0:
        print("Henüz kayıtlı kelime yok.")
        return

    print("\n--- Kelime Listesi ---")
    for i, kelime in enumerate(kelimeler, start=1):
        print(f"{i}. {kelime['ingilizce']} = {kelime['turkce']}")


def kelime_sil():
    kelimeleri_listele()

    if len(kelimeler) == 0:
        return

    try:
        secim = int(input("Silmek istediğiniz kelime numarası: "))

        if secim < 1 or secim > len(kelimeler):
            print("Hata: Geçersiz numara!")
            return

        silinen = kelimeler.pop(secim - 1)
        print(f"{silinen['ingilizce']} silindi.")

    except ValueError:
        print("Hata: Lütfen sayı giriniz.")


def kelime_guncelle():
    kelimeleri_listele()

    if len(kelimeler) == 0:
        return

    try:
        secim = int(input("Güncellenecek kelime numarası: "))

        if secim < 1 or secim > len(kelimeler):
            print("Hata: Geçersiz numara!")
            return

        yeni_ingilizce = input("Yeni İngilizce kelime: ").strip()
        yeni_turkce = input("Yeni Türkçe anlamı: ").strip()

        if yeni_ingilizce == "" or yeni_turkce == "":
            print("Hata: Boş değer girilemez!")
            return

        kelimeler[secim - 1]["ingilizce"] = yeni_ingilizce
        kelimeler[secim - 1]["turkce"] = yeni_turkce

        print("Kelime güncellendi.")

    except ValueError:
        print("Hata: Lütfen sayı giriniz.")


def menu():
    while True:
        print("\n===== Mini Kelime Ezber Uygulaması =====")
        print("1. Kelime Ekle")
        print("2. Kelimeleri Listele")
        print("3. Kelime Sil")
        print("4. Kelime Güncelle")
        print("5. Çıkış")

        secim = input("Seçiminiz: ")

        if secim == "1":
            kelime_ekle()

        elif secim == "2":
            kelimeleri_listele()

        elif secim == "3":
            kelime_sil()

        elif secim == "4":
            kelime_guncelle()

        elif secim == "5":
            print("Programdan çıkılıyor...")
            break

        else:
            print("Hata: Lütfen 1-5 arasında seçim yapınız.")


menu()
