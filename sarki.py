import requests

URL = "https://itunes.apple.com/search"


def sure_yaz(milisaniye):
    dakika = milisaniye // 60000
    saniye = (milisaniye // 1000) % 60
    return str(dakika) + ":" + str(saniye).zfill(2)


def api_ara(arama, tur):
    parametreler = {"term": arama, "entity": tur, "limit": 5, "country": "TR"}
    cevap = requests.get(URL, params=parametreler, timeout=10)
    cevap.raise_for_status()
    return cevap.json()["results"]


def sarki_ara(arama):
    sonuclar = api_ara(arama, "song")
    if not sonuclar:
        print("Sonuç bulunamadı.")
        return

    print("\nBulunan şarkılar:")
    for sira, sarki in enumerate(sonuclar, 1):
        print("\n" + str(sira) + ". " + sarki["trackName"])
        print("   Sanatçı:", sarki["artistName"])
        print("   Albüm:", sarki.get("collectionName", "Bilinmiyor"))
        print("   Yıl:", sarki["releaseDate"][:4])
        if "trackTimeMillis" in sarki:
            print("   Süre:", sure_yaz(sarki["trackTimeMillis"]))
        print("   Dinle:", sarki.get("previewUrl", "Yok"))


def album_ara(arama):
    sonuclar = api_ara(arama, "album")
    if not sonuclar:
        print("Sonuç bulunamadı.")
        return

    print("\nBulunan albümler:")
    for sira, album in enumerate(sonuclar, 1):
        print("\n" + str(sira) + ". " + album["collectionName"])
        print("   Sanatçı:", album["artistName"])
        print("   Yıl:", album["releaseDate"][:4])
        print("   Şarkı sayısı:", album.get("trackCount", "?"))


while True:
    print("\n=== Müzik Arama ===")
    print("1 - Şarkı ara")
    print("2 - Albüm ara")
    print("0 - Çıkış")
    secim = input("Seçimin: ").strip()

    if secim == "0":
        print("Çıkılıyor...")
        break
    elif secim == "1" or secim == "2":
        arama = input("Aranacak ad: ").strip()
        if arama == "":
            print("Boş arama yapılamaz.")
            continue
        try:
            if secim == "1":
                sarki_ara(arama)
            else:
                album_ara(arama)
        except requests.exceptions.RequestException:
            print("Bağlantı hatası: API'ye ulaşılamadı. İnternetini kontrol et.")
    else:
        print("Geçersiz seçim, 0, 1 veya 2 yaz.")