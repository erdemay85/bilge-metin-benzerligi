# bilge-metin-benzerligi
BİLGE yapay zeka modeli ile metin benzerliği analizi projesi
# BİLGE AI - Ders Notu Benzerlik Analizi

Merhaba! Bu proje, Türkçe metinler ve ders notları arasındaki benzerliği ölçmek için Google Colab üzerinde deneme amaçlı yaptığım bir çalışma. TÜBİTAK BİLGEM'in çıkardığı `BILGEM-AI/Bilge-embedding-1B` modelini kullanarak cümleleri sayılara (vektörlere) çeviriyorum ve birbirlerine ne kadar benzediklerini hesaplıyorum.

## Bu Projede Ne Yaptım?
* Hugging Face üzerinden `BILGEM-AI/Bilge-embedding-1B` modelini Colab'a çektim.
* Girdiğim Türkçe cümleleri 2048 boyutlu vektörlere dönüştürdüm.
* `scikit-learn` ile bu cümlelerin kosinüs benzerliğini hesapladım.
* Sonuçları daha rahat görebilmek için `matplotlib` ve `seaborn` kullanarak ısı haritası (heatmap) çizdirdim.
* Yapay zeka, Python, web tasarımı gibi 10 farklı kavramı birbiriyle karşılaştırıp modelin ne kadar iyi anladığını test ettim.

## Kullandıklarım
* Python 3 (Google Colab)
* `sentence-transformers` & `transformers`
* `huggingface-hub`
* `scikit-learn`, `numpy`
* `matplotlib` & `seaborn`

## Nasıl Çalıştırılır?
1. Dosyayı Google Colab'da açın.
2. En üstteki kurulum hücrelerini çalıştırıp kütüphaneleri indirin. (Sürüm hatası vermemesi için `huggingface-hub>=0.25.0,<2.0` kullandım.)
3. Model erişim izni istediği için Hugging Face'te model sayfasından onay almanız gerekiyor. Sonra not defterindeki `notebook_login()` kısmından token ile giriş yapabilirsiniz.
4. Diğer hücreleri sırayla çalıştırdığınızda skorlar ve grafik otomatik çıkacaktır.

## Çıkan Bazı Sonuçlar
İlk 3 cümledeki test sonuçları:
* **Yapay zeka nedir?** ↔ **Bilgisayar programcılığı nedir?** : `0.623`
* **Yapay zeka nedir?** ↔ **Python programlama dili** : `0.525`
* **Bilgisayar programcılığı nedir?** ↔ **Python programlama dili** : `0.654`

10'lu testte birbirine en yakın çıkan ikili:
* **Yapay zeka nedir?** ↔ **Makine öğrenmesi nedir?** : `0.764`

## Sıradaki Hedef
Kurulum kısmına `pypdf` ve `gradio` kütüphanelerini de ekledim. Şu an sadece yazdığım cümlelerle test yapıyor ama ileride doğrudan PDF ders notlarını yükleyip basit bir arayüz üzerinden arama/analiz yapabilecek hale getirmeyi düşünüyorum.
