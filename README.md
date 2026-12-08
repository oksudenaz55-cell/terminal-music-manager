# 🎧 CLI Müzik, Sanatçı ve Albüm Arama Uygulaması

Harici bir müzik API'sine bağlanarak terminal (komut satırı) üzerinden şarkı, sanatçı ve albüm sorgulaması yapan; şarkıların çıkış tarihlerini listeleyen ve 20-30 saniyelik ses önizlemelerini indirme imkânı sunan arka yüz uygulaması.

## 🚀 Özellikler
* **İnteraktif Terminal Menüsü:** Kullanıcı dostu sayısal menü (`1 - Şarkı Ara`, `2 - Sanatçı Ara`, `3 - Albüm Ara`) ile kolay navigasyon.
* **Şarkı ve Önizleme İndirme:** Aranan şarkıya ait 20-30 saniyelik ses önizleme bağlantısını (preview URL) getirir ve yerel bilgisayara indirilmesini sağlar.
* **Sanatçı Sorgulama:** Girilen sanatçı adına göre ilgili parçaları listeler.
* **Albüm ve Çıkış Tarihi Analizi:** Sanatçının albümlerini ve parçaların yayınlanma (çıkış) yıllarını kronolojik olarak görüntüler.

## 🛠️ Kullanılan Teknolojiler ve Kavramlar
* **Programlama Dili:** Python
* **Backend & Ağ İşlemleri:** REST API Entegrasyonu (`requests`), JSON Veri Ayrıştırma (Parsing), Dosya İndirme ve I/O İşlemleri
* **Arayüz:** Komut Satırı Arayüzü (CLI)

## 💻 Kurulum ve Çalıştırma
1. Depoyu bilgisayarınıza indirin veya klonlayın.
2. Gerekli kütüphaneyi yükleyin:
   ```bash
   pip install requests
